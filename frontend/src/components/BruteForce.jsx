import { useState } from 'react'
import { DEFAULT_TARGET } from '../config'

function BruteForce({ onStartScan, credentials }) {
  const [target, setTarget] = useState(DEFAULT_TARGET)
  const [service, setService] = useState('ssh')
  const [username, setUsername] = useState('')
  const [loading, setLoading] = useState(false)

  const handleStart = async () => {
    if (!target.trim()) return
    setLoading(true)
    await onStartScan({
      target: target.trim(),
      scan_type: 'brute_force',
      profile: 'normal',
      service,
      username: username || null,
    })
    setLoading(false)
  }

  return (
    <div className="fade-in">
      <div className="page-header">
        <div>
          <h2>Brute Force</h2>
          <p>Login-Credentials durch Wortlisten-Angriff testen</p>
        </div>
      </div>

      <div className="target-panel">
        <div className="target-row">
          <div className="target-input-wrap">
            <div className="input-group">
              <label>Ziel (IP / Domain)</label>
              <input
                id="bf-target-input"
                type="text"
                className="input-field"
                placeholder="z.B. 192.168.1.1"
                value={target}
                onChange={e => setTarget(e.target.value)}
                onKeyDown={e => e.key === 'Enter' && handleStart()}
              />
            </div>
          </div>

          <div className="input-group" style={{ minWidth: 150 }}>
            <label>Dienst</label>
            <select
              id="bf-service-select"
              className="input-field"
              value={service}
              onChange={e => setService(e.target.value)}
            >
              <option value="ssh">SSH (22)</option>
              <option value="ftp">FTP (21)</option>
              <option value="http">HTTP Login</option>
              <option value="mysql">MySQL (3306)</option>
              <option value="postgresql">PostgreSQL (5432)</option>
              <option value="rdp">RDP (3389)</option>
              <option value="smb">SMB (445)</option>
            </select>
          </div>

          <div className="input-group" style={{ minWidth: 150 }}>
            <label>Benutzername (optional)</label>
            <input
              id="bf-username-input"
              type="text"
              className="input-field"
              placeholder="z.B. admin"
              value={username}
              onChange={e => setUsername(e.target.value)}
            />
          </div>

          <button
            id="start-bf-btn"
            className="btn btn-danger"
            onClick={handleStart}
            disabled={!target.trim() || loading}
            style={{ height: 46 }}
          >
            {loading ? '⏳ Läuft...' : '🔓 Angriff starten'}
          </button>
        </div>
      </div>

      <div className="card" style={{ marginTop: 20 }}>
        <div className="card-title">Gefundene Credentials ({credentials.length})</div>
        {credentials.length === 0 ? (
          <div className="empty-state">
            <div className="empty-icon">🔑</div>
            <h3>Keine Credentials gefunden</h3>
            <p>Starte einen Brute-Force-Angriff, um Login-Daten zu finden.</p>
          </div>
        ) : (
          <div className="credentials-list">
            {credentials.map((cred, i) => (
              <div key={i} className={`credential-item ${cred.success ? 'success' : ''}`}>
                <span className="cred-service">{cred.service}</span>
                <span className="cred-host">{cred.host}:{cred.port}</span>
                <span style={{ color: 'var(--text-dim)' }}>→</span>
                <span className="cred-user">👤 {cred.username}</span>
                <span style={{ color: 'var(--text-dim)' }}>:</span>
                <span className="cred-pass">🔑 {cred.password || '(leer)'}</span>
                {cred.success && (
                  <span style={{
                    marginLeft: 'auto',
                    color: 'var(--green)',
                    fontSize: 12,
                    fontWeight: 700,
                  }}>
                    ✓ ERFOLG
                  </span>
                )}
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default BruteForce
