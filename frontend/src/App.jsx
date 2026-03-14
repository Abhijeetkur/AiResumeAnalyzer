import React, { useState } from 'react';
import './index.css';

function App() {
  const [jobDescription, setJobDescription] = useState('');
  const [resumeFile, setResumeFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState('');

  const handleFileChange = (e) => {
    if (e.target.files && e.target.files.length > 0) {
      const file = e.target.files[0];
      if (file.type !== 'application/pdf') {
        setError('Please upload a PDF file.');
        setResumeFile(null);
      } else {
        setError('');
        setResumeFile(file);
      }
    }
  };

  const handleAnalyze = async () => {
    if (!resumeFile) {
      setError('Please upload your PDF resume.');
      return;
    }
    if (!jobDescription.trim()) {
      setError('Please provide a job description.');
      return;
    }

    setLoading(true);
    setError('');
    setResults(null);

    const formData = new FormData();
    formData.append('resume', resumeFile);
    formData.append('job_description', jobDescription);

    try {
      const response = await fetch('http://127.0.0.1:8000/api/analyze', {
        method: 'POST',
        body: formData,
      });

      if (!response.ok) {
        let errData;
        try {
          errData = await response.json();
        } catch {
          throw new Error(`Server returned ${response.status}`);
        }
        throw new Error(errData.detail || 'Failed to analyze resume.');
      }

      const data = await response.json();
      setResults(data);
    } catch (err) {
      console.error(err);
      setError(err.message || 'An unexpected error occurred during analysis.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app-container">
      <header className="header">
        <h1>AI Resume Analyzer</h1>
        <p>Leverage the power of RAG and Gemini LLMs to instantly compare your resume to any job description. Designed for AI Engineers.</p>
      </header>

      <main>
        <div className="panel input-panel">
          {error && (
            <div style={{ color: 'var(--danger)', marginBottom: '1rem', padding: '1rem', background: 'rgba(239, 68, 68, 0.1)', borderRadius: '8px', border: '1px solid rgba(239, 68, 68, 0.2)' }}>
              <strong>Error:</strong> {error}
            </div>
          )}

          <div className="input-grid">
            <div className="form-group">
              <label>1. Upload Resume (PDF)</label>
              <p className="subtext">Your resume will be chunked and vectorized locally.</p>
              <div className={`file-drop ${resumeFile ? 'active' : ''}`} onClick={() => document.getElementById('resume-upload').click()}>
                <svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" style={{color: 'var(--primary-hover)'}}>
                  <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                  <polyline points="14 2 14 8 20 8"></polyline>
                  <line x1="12" y1="18" x2="12" y2="12"></line>
                  <line x1="9" y1="15" x2="15" y2="15"></line>
                </svg>
                {resumeFile ? (
                  <p className="selected">Selected: {resumeFile.name}</p>
                ) : (
                  <p>Click to browse PDF</p>
                )}
                <input 
                  id="resume-upload" 
                  type="file" 
                  accept=".pdf" 
                  onChange={handleFileChange} 
                  style={{ display: 'none' }} 
                />
              </div>
            </div>
          </div>

          <div className="form-group" style={{ marginBottom: '2rem' }}>
            <label>2. Job Description</label>
            <p className="subtext">Paste the target JD here.</p>
            <textarea 
              placeholder="e.g. We are looking for an AI Engineer with experience in React, Python, FastAPI..."
              value={jobDescription}
              onChange={(e) => setJobDescription(e.target.value)}
            ></textarea>
          </div>

          <button 
            className="btn-primary" 
            onClick={handleAnalyze} 
            disabled={loading}
          >
            {loading ? (
              <><span className="spinner"></span> Analyzing Vector Embeddings...</>
            ) : (
              'Run AI Analysis'
            )}
          </button>
        </div>

        {results && (
          <div className="results-container">
            <div className="panel score-panel">
              <div className="score-circle" style={{"--score": results.MatchPercentage || 0}}>
                <span>{results.MatchPercentage}%</span>
              </div>
              <div className="summary">
                <h3>Executive Summary</h3>
                <p style={{color: 'var(--text-muted)'}}>{results.Summary}</p>
                
                {results.MissingKeywords && results.MissingKeywords.length > 0 && (
                  <div style={{marginTop: '1.5rem'}}>
                    <strong style={{color: '#F87171'}}>Missing Keywords detected by ATS:</strong>
                    <div className="tags">
                      {results.MissingKeywords.map((k, i) => (
                        <span key={i} className="tag">{k}</span>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            </div>

            <div className="grid-2">
              <div className="panel list-card">
                <h3 style={{color: 'var(--success)'}}>💪 Core Strengths</h3>
                <ul>
                  {(results.Strengths || []).map((s, i) => (
                    <li key={i}>{s}</li>
                  ))}
                </ul>
              </div>
              <div className="panel list-card">
                <h3 style={{color: 'var(--warning)'}}>📈 Suggested Improvements</h3>
                <ul>
                  {(results.ImprovementSuggestions || []).map((s, i) => (
                    <li key={i}>{s}</li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;
