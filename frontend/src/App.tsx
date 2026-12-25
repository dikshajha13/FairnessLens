
import { useState } from "react";
import "./App.css";

function App() {
  const [file, setFile] = useState<File | null>(null);
  const [results, setResults] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const formatFileSize = (bytes: number) => {
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024)
    return `${(bytes / 1024).toFixed(2)} KB`;

  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
};

  const handleUpload = async () => {
    if (!file) {
      setError("Please select a CSV file first.");
      return;
    }

    setLoading(true);
    setError("");
    setResults(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/upload", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Upload failed");
      }

      setResults(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Something went wrong");
    } finally {
      setLoading(false);
    }
  };

  const analysis = results?.analysis;

  return (
    <div className="app">
      <header className="header">
        <h1>FairnessLens</h1>
        <p>Dataset Analysis & Cleaning Platform</p>
      </header>

      <main className="container">
        <section className="upload-card">
          <h2>Upload Dataset</h2>
          <p>Upload a CSV file to analyse and clean your data.</p>

          <input
            type="file"
            accept=".csv"
            title="Upload a CSV dataset to begin your analysis"
            onChange={(e) => setFile(e.target.files?.[0] || null)}
          />

          <button onClick={handleUpload} disabled={loading}>
            {loading ? "Processing..." : "Analyse Dataset"}
          </button>

          {error && <p className="error">{error}</p>}
        </section>

        {file && (
          <section className="results-section">
            <h2>Selected Dataset</h2>

            <div className="dataset-overview">
              <h3>{file.name}</h3>

              <p>Size: {formatFileSize(file.size)}</p>

              <p>Format: CSV</p>

              <p>Upload Status: Ready</p>

              <button
                onClick={() => {
                  setFile(null);
                  setResults(null);
                  setError("");
                }}
              >
                Remove Dataset
              </button>
            </div>
          </section>
        )}

        {analysis && (
          <>
            <section className="results-section">
              <h2>Dataset Overview</h2>

              <div className="stats-grid">
                <div className="stat-card">
                  <h3>{analysis.dataset_info.Rows}</h3>
                  <p>Original Rows</p>
                </div>

                <div className="stat-card">
                  <h3>{analysis.dataset_info.Columns}</h3>
                  <p>Columns</p>
                </div>

                <div className="stat-card">
                  <h3>{analysis.missing_percentage.toFixed(2)}%</h3>
                  <p>Missing Values</p>
                </div>

                <div className="stat-card">
                  <h3>{analysis.duplicate_count}</h3>
                  <p>Duplicate Rows</p>
                </div>
              </div>
            </section>

            <section className="results-section">
              <h2>Data Quality Analysis</h2>

              <div className="quality-card">
                <p>Invalid Entries: <strong>{analysis.invalid_entries_count}</strong></p>
                <p>Domain Violations: <strong>{analysis.domain_violations_count}</strong></p>
                <p>Original Rows: <strong>{analysis.original_rows}</strong></p>
                <p>Cleaned Rows: <strong>{analysis.cleaned_rows}</strong></p>
              </div>
            </section>

            <section className="results-section">
              <h2>Outlier Detection</h2>

              {Object.entries(analysis.outliers).map(([column, value]: [string, any]) => (
                <div className="quality-card" key={column}>
                  <h3>{column}</h3>
                  <p>Outliers: {value.count}</p>
                  <p>Method: {value.method}</p>
                  <p>Reason: {value.reason}</p>
                </div>
              ))}
            </section>

            <section className="results-section">
              <h2>Cleaned Dataset Preview</h2>

              <div className="table-wrapper">
                <table>
                  <thead>
                    <tr>
                      {Object.keys(results.cleaned_data[0] || {}).map((column) => (
                        <th key={column}>{column}</th>
                      ))}
                    </tr>
                  </thead>

                  <tbody>
                    {results.cleaned_data.map((row: any, index: number) => (
                      <tr key={index}>
                        {Object.values(row).map((value: any, i: number) => (
                          <td key={i}>{value ?? "—"}</td>
                        ))}
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </section>
          </>
        )}
      </main>
    </div>
  );
}

export default App;
