import React, { useEffect, useState } from 'react';

const API_URL = 'https://skill-knowledge-graph.onrender.com';

function App() {
  const [projects, setProjects] = useState([]);
  const [developers, setDevelopers] = useState([]);
  const [selectedDev, setSelectedDev] = useState('');
  const [selectedProject, setSelectedProject] = useState('');
  const [skillGap, setSkillGap] = useState(null);
  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);
  const [error, setError] = useState(null);

  // Fetch initial graph data
  useEffect(() => {
    fetch(`${API_URL}/api/initial-data`)
      .then((res) => {
        if (!res.ok) {
          throw new Error('Failed to reach backend server.');
        }
        return res.json();
      })
      .then((data) => {
        setProjects(data.projects || []);
        setDevelopers(data.developers || []);

        if (data.developers?.length > 0) {
          setSelectedDev(data.developers[0].id);
        }

        if (data.projects?.length > 0) {
          setSelectedProject(data.projects[0].id);
        }

        setLoading(false);
      })
      .catch((err) => {
        console.error('Initial data error:', err);
        setError(err.message);
        setLoading(false);
      });
  }, []);

  // Fetch skill gap
  const handleAnalyzeSkillGap = () => {
    if (!selectedDev || !selectedProject) {
      return;
    }

    setAnalyzing(true);
    setSkillGap(null);

    fetch(
      `${API_URL}/api/skill-gap?dev_id=${selectedDev}&project_id=${selectedProject}`
    )
      .then((res) => {
        if (!res.ok) {
          throw new Error('Error performing skill gap query.');
        }

        return res.json();
      })
      .then((data) => {
        // Backend directly returns an array
        setSkillGap(data);
        setAnalyzing(false);
      })
      .catch((err) => {
        console.error('Skill gap query error:', err);
        setAnalyzing(false);
        setError(err.message);
      });
  };

  if (loading) {
    return (
      <div style={styles.container}>
        <div style={styles.card}>
          <h2>Loading CognoDB Graph...</h2>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div style={styles.container}>
        <div
          style={{
            ...styles.card,
            borderColor: '#ef4444',
          }}
        >
          <h2 style={{ color: '#ef4444' }}>
            Backend Connection Error
          </h2>

          <p>{error}</p>
        </div>
      </div>
    );
  }

  return (
    <div style={styles.container}>

      {/* Header */}
      <header style={styles.header}>
        <h1 style={{ margin: 0 }}>
          Skill & Knowledge Graph
        </h1>

        <p style={{ color: '#64748b', marginTop: '5px' }}>
          Powered by CognoDB Cloud & OpenCypher
        </p>
      </header>

      {/* Control Panel */}
      <div style={styles.card}>

        <h2 style={styles.cardTitle}>
          Skill Gap Analysis
        </h2>

        <div style={styles.grid}>

          {/* Developer */}
          <div>
            <label style={styles.label}>
              Select Developer:
            </label>

            <select
              style={styles.select}
              value={selectedDev}
              onChange={(e) =>
                setSelectedDev(e.target.value)
              }
            >
              {developers.map((dev) => (
                <option key={dev.id} value={dev.id}>
                  {dev.name} ({dev.id})
                </option>
              ))}
            </select>
          </div>

          {/* Project */}
          <div>
            <label style={styles.label}>
              Select Target Project:
            </label>

            <select
              style={styles.select}
              value={selectedProject}
              onChange={(e) =>
                setSelectedProject(e.target.value)
              }
            >
              {projects.map((proj) => (
                <option key={proj.id} value={proj.id}>
                  {proj.name} ({proj.id})
                </option>
              ))}
            </select>
          </div>

        </div>

        <button
          style={styles.button}
          onClick={handleAnalyzeSkillGap}
          disabled={analyzing}
        >
          {analyzing
            ? 'Traversing Graph...'
            : 'Analyze Skill Gap'}
        </button>

      </div>

      {/* Results */}
      {skillGap !== null && (
        <div
          style={{
            ...styles.card,
            marginTop: '20px',
          }}
        >

          <h3 style={styles.cardTitle}>
            Graph Traversal Results
          </h3>

          {skillGap.length > 0 ? (

            <div>

              <p
                style={{
                  fontWeight: '600',
                  color: '#dc2626',
                }}
              >
                Missing Skills Required for Project:
              </p>

              <ul>
                {skillGap.map((skill) => (
                  <li
                    key={skill.id}
                    style={{
                      marginBottom: '10px',
                    }}
                  >
                    <strong>{skill.name}</strong>
                    {' — '}
                    Category:{' '}
                    {skill.category || 'N/A'}
                  </li>
                ))}
              </ul>

            </div>

          ) : (

            <p
              style={{
                color: '#16a34a',
                fontWeight: '600',
              }}
            >
              No skill gaps found! This developer meets
              all requirements for the project.
            </p>

          )}

        </div>
      )}

    </div>
  );
}


// UI Styles
const styles = {

  container: {
    maxWidth: '800px',
    margin: '40px auto',
    padding: '0 20px',
    fontFamily:
      'system-ui, -apple-system, sans-serif',
    color: '#1e293b',
  },

  header: {
    textAlign: 'center',
    marginBottom: '30px',
    display: 'flex',
    flexDirection: 'column',
    alignItems: 'center',
    gap: '8px',
  },

  card: {
    backgroundColor: '#ffffff',
    padding: '24px',
    borderRadius: '12px',
    boxShadow:
      '0 4px 6px -1px rgba(0,0,0,0.1), 0 2px 4px -2px rgba(0,0,0,0.1)',
    border: '1px solid #e2e8f0',
  },

  cardTitle: {
    marginTop: 0,
    fontSize: '1.25rem',
    color: '#0f172a',
  },

  grid: {
    display: 'grid',
    gridTemplateColumns: '1fr 1fr',
    gap: '20px',
    marginBottom: '20px',
  },

  label: {
    display: 'block',
    fontSize: '0.875rem',
    fontWeight: '600',
    marginBottom: '6px',
    color: '#475569',
  },

  select: {
    width: '100%',
    padding: '10px',
    borderRadius: '6px',
    border: '1px solid #cbd5e1',
    fontSize: '1rem',
  },

  button: {
    backgroundColor: '#2563eb',
    color: '#ffffff',
    border: 'none',
    padding: '12px 20px',
    borderRadius: '6px',
    fontSize: '1rem',
    fontWeight: '600',
    cursor: 'pointer',
    width: '100%',
  },
};

export default App;