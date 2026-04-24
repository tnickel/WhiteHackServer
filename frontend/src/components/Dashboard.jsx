function Dashboard({ stats, jobs, onCancelJob, onClearJobs, connected }) {
  const jobList = Object.values(jobs).sort((a, b) =>
    new Date(b.started_at) - new Date(a.started_at)
  )

  return (
    <div className="fade-in">
      <div className="hero-banner">
        <img src="/images/hero-banner.png" alt="WhiteHack Command Center" />
        <div className="hero-overlay">
          <div className="hero-text">
            <h2>WhiteHack Command Center</h2>
            <p>Penetration Testing Orchestration Platform - Alle Tools unter einer Haube</p>
          </div>
        </div>
        <div className="scan-line"></div>
      </div>

      <div className="page-header">
        <div>
          <h2>Dashboard</h2>
          <p>Uebersicht aller Scans und Ergebnisse</p>
        </div>
        {jobList.length > 0 && (
          <button className="btn btn-ghost" onClick={onClearJobs}>
            🗑️ Abgeschlossene loeschen
          </button>
        )}
      </div>

      <div className="stats-grid">
        <div className="stat-card cyan">
          <span className="stat-label">Scans gesamt</span>
          <span className="stat-value">{stats.total_scans}</span>
        </div>
        <div className="stat-card green">
          <span className="stat-label">Offene Ports</span>
          <span className="stat-value">{stats.total_ports}</span>
        </div>
        <div className="stat-card red">
          <span className="stat-label">Schwachstellen</span>
          <span className="stat-value">{stats.total_vulns}</span>
        </div>
        <div className="stat-card orange">
          <span className="stat-label">Laufend</span>
          <span className="stat-value">{stats.running}</span>
        </div>
        <div className="stat-card purple">
          <span className="stat-label">Credentials</span>
          <span className="stat-value">{stats.total_credentials}</span>
        </div>
      </div>

      <div className="card">
        <div className="card-title">Scan-Verlauf</div>
        {jobList.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon">🔍</div>
            <h3>Noch keine Scans</h3>
            <p>Starte deinen ersten Scan über den Menüpunkt "Neuer Scan"</p>
          </div>
        ) : (
          <div className="jobs-grid">
            {jobList.map(job => (
              <div className="job-card" key={job.job_id}>
                <div className="job-info">
                  <span className="job-target">{job.target}</span>
                  <span className="job-meta">
                    {job.scan_type.toUpperCase()} · {job.profile} ·
                    {job.ports?.length || 0} Ports ·
                    {job.vulnerabilities?.length || 0} Vulns ·
                    {new Date(job.started_at).toLocaleTimeString('de-DE')}
                  </span>
                  {job.status === 'running' && (
                    <div className="progress-bar">
                      <div className="progress-fill"
                           style={{ width: `${job.progress}%` }} />
                    </div>
                  )}
                </div>
                <div style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
                  <span className={`status-pill ${job.status}`}>
                    {job.status === 'running' ? `${job.progress}%` : job.status}
                  </span>
                  {job.status === 'running' && (
                    <button className="btn btn-danger"
                            style={{ padding: '6px 12px', fontSize: 12 }}
                            onClick={() => onCancelJob(job.job_id)}>
                      ✕
                    </button>
                  )}
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default Dashboard
