import { useRef } from 'react'

function Report({ jobs, allVulns, allPorts, allCredentials }) {
  const reportRef = useRef(null)
  const jobList = Object.values(jobs).sort((a, b) =>
    new Date(b.started_at) - new Date(a.started_at)
  )

  const completed = jobList.filter(j => j.status === 'completed')
  const failed = jobList.filter(j => j.status === 'failed')

  const severityCounts = {
    critical: allVulns.filter(v => v.severity === 'critical').length,
    high: allVulns.filter(v => v.severity === 'high').length,
    medium: allVulns.filter(v => v.severity === 'medium').length,
    low: allVulns.filter(v => v.severity === 'low').length,
    info: allVulns.filter(v => v.severity === 'info').length,
  }

  const riskScore = Math.min(100,
    severityCounts.critical * 25 +
    severityCounts.high * 15 +
    severityCounts.medium * 5 +
    severityCounts.low * 1
  )

  const riskLevel = riskScore >= 75 ? 'CRITICAL' :
    riskScore >= 50 ? 'HIGH' :
    riskScore >= 25 ? 'MEDIUM' : 'LOW'

  const riskColor = riskScore >= 75 ? 'var(--red)' :
    riskScore >= 50 ? 'var(--orange)' :
    riskScore >= 25 ? 'var(--yellow)' : 'var(--green)'

  const now = new Date()
  const reportDate = now.toLocaleDateString('de-DE', {
    day: '2-digit', month: '2-digit', year: 'numeric'
  })
  const reportTime = now.toLocaleTimeString('de-DE', {
    hour: '2-digit', minute: '2-digit'
  })

  const uniqueTargets = [...new Set(jobList.map(j => j.target))]
  const toolsUsed = [...new Set(jobList.map(j => j.scan_type))]

  const handleExportPDF = () => {
    const printWindow = window.open('', '_blank')
    if (!printWindow) return

    const content = reportRef.current.innerHTML

    printWindow.document.write(`<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8">
  <title>WhiteHack Penetration Test Report - ${reportDate}</title>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;700&display=swap');
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      font-family: 'Inter', sans-serif;
      background: #fff;
      color: #1a1a2e;
      padding: 40px;
      font-size: 11px;
      line-height: 1.6;
    }
    .report-cover { text-align: center; padding: 40px 0 30px; border-bottom: 3px solid #0e1320; margin-bottom: 30px; }
    .report-cover h1 { font-size: 28px; font-weight: 900; color: #0e1320; letter-spacing: -0.5px; }
    .report-cover .subtitle { font-size: 14px; color: #555; margin-top: 6px; }
    .report-cover .meta { font-size: 11px; color: #888; margin-top: 12px; }
    .report-cover .logo-text { font-size: 12px; color: #00b8d4; font-weight: 700; margin-top: 16px; letter-spacing: 2px; text-transform: uppercase; }

    h2 { font-size: 16px; font-weight: 800; color: #0e1320; margin: 24px 0 12px; padding-bottom: 6px; border-bottom: 2px solid #eee; }
    h3 { font-size: 13px; font-weight: 700; color: #333; margin: 16px 0 8px; }

    .summary-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin: 16px 0; }
    .summary-box { border: 1px solid #e0e0e0; border-radius: 8px; padding: 14px; text-align: center; }
    .summary-box .label { font-size: 10px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.8px; color: #888; }
    .summary-box .value { font-size: 28px; font-weight: 800; margin-top: 4px; }

    .risk-banner { display: flex; align-items: center; gap: 20px; padding: 18px 24px; border-radius: 10px; margin: 16px 0; }
    .risk-banner .score { font-size: 36px; font-weight: 900; }
    .risk-banner .info h3 { margin: 0; font-size: 14px; }
    .risk-banner .info p { font-size: 11px; color: #555; margin-top: 2px; }

    table { width: 100%; border-collapse: collapse; margin: 12px 0; font-size: 10px; }
    th { text-align: left; padding: 8px 10px; background: #f5f5f5; font-weight: 700; text-transform: uppercase; letter-spacing: 0.5px; font-size: 9px; color: #666; border-bottom: 2px solid #ddd; }
    td { padding: 8px 10px; border-bottom: 1px solid #eee; vertical-align: top; }
    tr:hover { background: #fafafa; }

    .severity { display: inline-block; padding: 2px 8px; border-radius: 12px; font-size: 9px; font-weight: 700; text-transform: uppercase; }
    .severity.critical { background: #fee; color: #c00; }
    .severity.high { background: #fff3e0; color: #e65100; }
    .severity.medium { background: #fffde7; color: #f57f17; }
    .severity.low { background: #e0f7fa; color: #006064; }
    .severity.info { background: #f5f5f5; color: #888; }

    .status { display: inline-block; padding: 2px 8px; border-radius: 12px; font-size: 9px; font-weight: 700; text-transform: uppercase; }
    .status.completed { background: #e8f5e9; color: #2e7d32; }
    .status.failed { background: #fee; color: #c00; }

    .cred-row { font-family: 'JetBrains Mono', monospace; font-size: 10px; }
    .cred-success { color: #2e7d32; font-weight: 700; }

    .footer { margin-top: 40px; padding-top: 16px; border-top: 2px solid #eee; text-align: center; font-size: 9px; color: #aaa; }
    .page-break { page-break-before: always; }

    @media print {
      body { padding: 20px; }
      .no-print { display: none !important; }
    }
  </style>
</head>
<body>${content}
  <div class="footer">
    <p>Generiert von <strong>WhiteHack Penetration Testing Platform</strong> | ki-software-schmiede.de</p>
    <p>Dieser Report ist vertraulich und nur fuer den autorisierten Empfaenger bestimmt.</p>
  </div>
</body>
</html>`)

    printWindow.document.close()
    setTimeout(() => { printWindow.print() }, 500)
  }

  return (
    <div className="fade-in">
      <div className="page-header">
        <div>
          <h2>Penetration Test Report</h2>
          <p>Professioneller Sicherheitsbericht ueber alle durchgefuehrten Tests</p>
        </div>
        <button className="btn btn-primary" onClick={handleExportPDF}
          disabled={jobList.length === 0}>
          📄 Als PDF exportieren
        </button>
      </div>

      {jobList.length === 0 ? (
        <div className="card">
          <div className="empty-state">
            <div className="empty-icon">📋</div>
            <h3>Kein Report verfuegbar</h3>
            <p>Starte zuerst einen Scan, um einen Report zu generieren.</p>
          </div>
        </div>
      ) : (
        <>
          {/* Live Preview */}
          <div className="report-preview" ref={reportRef}>

            {/* Cover */}
            <div className="report-cover" style={{ textAlign: 'center', marginBottom: 28 }}>
              <div style={{
                fontSize: 12, fontWeight: 700, color: 'var(--cyan)',
                letterSpacing: 3, textTransform: 'uppercase', marginBottom: 8,
              }}>WhiteHack Security</div>
              <h2 style={{ fontSize: 28, fontWeight: 900 }}>Penetration Test Report</h2>
              <p style={{ color: 'var(--text-secondary)', marginTop: 4 }}>
                Automatisierter Sicherheitstest - {reportDate} {reportTime}
              </p>
              <div style={{
                marginTop: 16, fontSize: 12, color: 'var(--text-dim)',
                display: 'flex', justifyContent: 'center', gap: 24,
              }}>
                <span>Ziele: <strong style={{ color: 'var(--text-primary)' }}>
                  {uniqueTargets.join(', ')}</strong></span>
                <span>Tools: <strong style={{ color: 'var(--text-primary)' }}>
                  {toolsUsed.map(t => t.toUpperCase()).join(', ')}</strong></span>
              </div>
            </div>

            {/* Risk Score */}
            <div className="card" style={{ marginBottom: 20 }}>
              <div className="card-title">Risikobewertung</div>
              <div style={{
                display: 'flex', alignItems: 'center', gap: 24,
                padding: '12px 0',
              }}>
                <div style={{
                  width: 90, height: 90, borderRadius: '50%',
                  border: `4px solid ${riskColor}`,
                  display: 'flex', flexDirection: 'column',
                  alignItems: 'center', justifyContent: 'center',
                  boxShadow: `0 0 20px ${riskColor}30`,
                  flexShrink: 0,
                }}>
                  <span style={{ fontSize: 28, fontWeight: 900, color: riskColor }}>
                    {riskScore}
                  </span>
                  <span style={{ fontSize: 9, fontWeight: 700, color: riskColor,
                    textTransform: 'uppercase' }}>{riskLevel}</span>
                </div>
                <div>
                  <h3 style={{ fontSize: 16, fontWeight: 700, marginBottom: 4 }}>
                    Gesamtrisiko: {riskLevel}
                  </h3>
                  <p style={{ fontSize: 13, color: 'var(--text-secondary)', lineHeight: 1.6 }}>
                    {riskScore >= 75
                      ? 'Kritische Schwachstellen gefunden! Sofortige Massnahmen erforderlich.'
                      : riskScore >= 50
                      ? 'Schwerwiegende Schwachstellen erfordern zeitnahe Behebung.'
                      : riskScore >= 25
                      ? 'Mittlere Risiken vorhanden. Planung von Gegenmassnahmen empfohlen.'
                      : 'Geringe Risiken. Regelmaessige Pruefung beibehalten.'}
                  </p>
                </div>
              </div>
            </div>

            {/* Summary Stats */}
            <div className="stats-grid" style={{ marginBottom: 20 }}>
              <div className="stat-card cyan">
                <span className="stat-label">Scans gesamt</span>
                <span className="stat-value">{jobList.length}</span>
              </div>
              <div className="stat-card green">
                <span className="stat-label">Erfolgreich</span>
                <span className="stat-value">{completed.length}</span>
              </div>
              <div className="stat-card red">
                <span className="stat-label">Schwachstellen</span>
                <span className="stat-value">{allVulns.length}</span>
              </div>
              <div className="stat-card purple">
                <span className="stat-label">Offene Ports</span>
                <span className="stat-value">{allPorts.length}</span>
              </div>
            </div>

            {/* Severity Breakdown */}
            <div className="card" style={{ marginBottom: 20 }}>
              <div className="card-title">Schwachstellen nach Schweregrad</div>
              <div style={{ display: 'flex', gap: 8, marginTop: 12 }}>
                {[
                  { label: 'Critical', count: severityCounts.critical, color: 'var(--red)' },
                  { label: 'High', count: severityCounts.high, color: 'var(--orange)' },
                  { label: 'Medium', count: severityCounts.medium, color: 'var(--yellow)' },
                  { label: 'Low', count: severityCounts.low, color: 'var(--cyan)' },
                  { label: 'Info', count: severityCounts.info, color: 'var(--text-dim)' },
                ].map(s => (
                  <div key={s.label} style={{
                    flex: 1, textAlign: 'center', padding: '12px 8px',
                    borderRadius: 'var(--radius-sm)',
                    background: 'rgba(255,255,255,0.03)',
                    border: `1px solid rgba(255,255,255,0.08)`,
                  }}>
                    <div style={{ fontSize: 24, fontWeight: 800, color: s.color }}>
                      {s.count}
                    </div>
                    <div style={{
                      fontSize: 10, fontWeight: 600, color: 'var(--text-dim)',
                      textTransform: 'uppercase', letterSpacing: 0.5, marginTop: 4,
                    }}>{s.label}</div>
                  </div>
                ))}
              </div>
              {/* Bar Chart */}
              {allVulns.length > 0 && (
                <div style={{ marginTop: 16 }}>
                  {['critical', 'high', 'medium', 'low'].map(sev => {
                    const count = severityCounts[sev]
                    const pct = allVulns.length > 0 ? (count / allVulns.length) * 100 : 0
                    const colors = { critical: 'var(--red)', high: 'var(--orange)',
                      medium: 'var(--yellow)', low: 'var(--cyan)' }
                    return (
                      <div key={sev} style={{
                        display: 'flex', alignItems: 'center', gap: 12,
                        marginBottom: 6,
                      }}>
                        <span style={{
                          width: 60, fontSize: 10, fontWeight: 600,
                          textTransform: 'uppercase', color: 'var(--text-dim)',
                        }}>{sev}</span>
                        <div style={{
                          flex: 1, height: 8, borderRadius: 4,
                          background: 'rgba(255,255,255,0.05)',
                          overflow: 'hidden',
                        }}>
                          <div style={{
                            width: `${pct}%`, height: '100%', borderRadius: 4,
                            background: colors[sev],
                            transition: 'width 0.5s ease',
                          }} />
                        </div>
                        <span style={{
                          width: 30, fontSize: 11, fontWeight: 700,
                          color: colors[sev], textAlign: 'right',
                        }}>{count}</span>
                      </div>
                    )
                  })}
                </div>
              )}
            </div>

            {/* Vulnerabilities Table */}
            {allVulns.length > 0 && (
              <div className="card" style={{ marginBottom: 20 }}>
                <div className="card-title">Gefundene Schwachstellen ({allVulns.length})</div>
                <table className="vuln-table">
                  <thead>
                    <tr>
                      <th>#</th>
                      <th>Severity</th>
                      <th>Name</th>
                      <th>CVE</th>
                      <th>Tool</th>
                      <th>Beschreibung</th>
                    </tr>
                  </thead>
                  <tbody>
                    {[...allVulns].sort((a, b) => {
                      const order = { critical: 0, high: 1, medium: 2, low: 3, info: 4 }
                      return (order[a.severity] ?? 5) - (order[b.severity] ?? 5)
                    }).map((v, i) => (
                      <tr key={i}>
                        <td style={{ color: 'var(--text-dim)', fontWeight: 600 }}>{i + 1}</td>
                        <td>
                          <span className={`severity-badge ${v.severity}`}>{v.severity}</span>
                        </td>
                        <td style={{ fontWeight: 600, maxWidth: 200 }}>{v.name}</td>
                        <td style={{ fontFamily: "'JetBrains Mono', monospace", fontSize: 11 }}>
                          {v.cve || '—'}
                        </td>
                        <td style={{ fontSize: 11, color: 'var(--text-dim)' }}>
                          {v.tool}
                        </td>
                        <td style={{ fontSize: 11, color: 'var(--text-secondary)',
                          maxWidth: 280, lineHeight: 1.5 }}>
                          {v.description}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}

            {/* Credentials */}
            {allCredentials.length > 0 && (
              <div className="card" style={{ marginBottom: 20 }}>
                <div className="card-title">
                  Gefundene Credentials ({allCredentials.length})
                </div>
                <table className="vuln-table">
                  <thead>
                    <tr>
                      <th>Dienst</th>
                      <th>Host</th>
                      <th>Port</th>
                      <th>Benutzer</th>
                      <th>Passwort</th>
                      <th>Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    {allCredentials.map((c, i) => (
                      <tr key={i}>
                        <td style={{ fontWeight: 600 }}>{c.service}</td>
                        <td style={{ fontFamily: "'JetBrains Mono', monospace", fontSize: 11 }}>
                          {c.host}
                        </td>
                        <td>{c.port}</td>
                        <td style={{ color: 'var(--orange)', fontWeight: 600 }}>{c.username}</td>
                        <td style={{ color: 'var(--green)', fontWeight: 600,
                          fontFamily: "'JetBrains Mono', monospace", fontSize: 11 }}>
                          {c.password}
                        </td>
                        <td>
                          {c.success ? (
                            <span style={{ color: 'var(--green)', fontWeight: 700, fontSize: 11 }}>
                              ✓ ERFOLG
                            </span>
                          ) : (
                            <span style={{ color: 'var(--text-dim)', fontSize: 11 }}>—</span>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            )}

            {/* Scan History */}
            <div className="card" style={{ marginBottom: 20 }}>
              <div className="card-title">Scan-Protokoll ({jobList.length} Scans)</div>
              <table className="vuln-table">
                <thead>
                  <tr>
                    <th>Job-ID</th>
                    <th>Ziel</th>
                    <th>Typ</th>
                    <th>Profil</th>
                    <th>Status</th>
                    <th>Ports</th>
                    <th>Vulns</th>
                    <th>Gestartet</th>
                  </tr>
                </thead>
                <tbody>
                  {jobList.map(j => (
                    <tr key={j.job_id}>
                      <td style={{ fontFamily: "'JetBrains Mono', monospace", fontSize: 11,
                        color: 'var(--cyan)' }}>
                        {j.job_id}
                      </td>
                      <td style={{ fontWeight: 600,
                        fontFamily: "'JetBrains Mono', monospace", fontSize: 12 }}>
                        {j.target}
                      </td>
                      <td style={{ fontSize: 11, textTransform: 'uppercase' }}>
                        {j.scan_type}
                      </td>
                      <td style={{ fontSize: 11 }}>{j.profile}</td>
                      <td>
                        <span className={`status-pill ${j.status}`}>{j.status}</span>
                      </td>
                      <td>{j.ports?.length || 0}</td>
                      <td>{j.vulnerabilities?.length || 0}</td>
                      <td style={{ fontSize: 11, color: 'var(--text-dim)' }}>
                        {new Date(j.started_at).toLocaleString('de-DE')}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

          </div>
        </>
      )}
    </div>
  )
}

export default Report
