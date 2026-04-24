import { useState } from 'react'
import { DEFAULT_TARGET } from '../config'

const SCAN_PROFILES = [
  {
    id: 'nmap', icon: '🔎', name: 'Port Scan',
    desc: 'Nmap Port & Service Detection',
    type: 'nmap',
  },
  {
    id: 'nuclei', icon: '☢️', name: 'Vulnerability Scan',
    desc: 'Nuclei CVE & Schwachstellen-Check',
    type: 'nuclei',
  },
  {
    id: 'zap', icon: '🌐', name: 'Web App Scan',
    desc: 'OWASP ZAP – SQL Injection, XSS, CSRF',
    type: 'zap',
  },
  {
    id: 'metasploit', icon: '💀', name: 'Exploit Scan',
    desc: 'Metasploit – Bekannte Exploits testen',
    type: 'metasploit',
  },
  {
    id: 'full', icon: '⚡', name: 'Full Scan',
    desc: 'Alle Tools nacheinander ausführen',
    type: 'full_scan',
  },
]

const PROFILES = [
  { id: 'stealth', name: 'Stealth', desc: 'Langsam & unauffällig' },
  { id: 'normal', name: 'Normal', desc: 'Ausgewogene Geschwindigkeit' },
  { id: 'aggressive', name: 'Aggressive', desc: 'Schnell & laut' },
]

function TargetInput({ onStartScan }) {
  const [target, setTarget] = useState(DEFAULT_TARGET)
  const [selectedScan, setSelectedScan] = useState('nmap')
  const [profile, setProfile] = useState('normal')
  const [ports, setPorts] = useState('')
  const [loading, setLoading] = useState(false)

  const handleScan = async () => {
    if (!target.trim()) return
    setLoading(true)

    const scanType = SCAN_PROFILES.find(p => p.id === selectedScan)
    await onStartScan({
      target: target.trim(),
      scan_type: scanType.type,
      profile: profile,
      ports: ports || null,
    })

    setLoading(false)
  }

  return (
    <div className="fade-in">
      <div className="page-header">
        <div>
          <h2>Neuer Scan</h2>
          <p>Ziel eingeben, Scan-Typ waehlen und starten</p>
        </div>
        <img src="/images/scan-illustration.png" alt="Scan"
          style={{ height: 60, borderRadius: 8, opacity: 0.85 }} />
      </div>

      <div className="target-panel">
        <div className="target-row">
          <div className="target-input-wrap">
            <div className="input-group">
              <label>Ziel (IP / Domain / CIDR)</label>
              <input
                id="target-input"
                type="text"
                className="input-field"
                placeholder="z.B. 192.168.1.1 oder example.com"
                value={target}
                onChange={e => setTarget(e.target.value)}
                onKeyDown={e => e.key === 'Enter' && handleScan()}
              />
            </div>
          </div>

          <div className="input-group" style={{ minWidth: 180 }}>
            <label>Ports (optional)</label>
            <input
              id="ports-input"
              type="text"
              className="input-field"
              placeholder="1-1000 oder 22,80,443"
              value={ports}
              onChange={e => setPorts(e.target.value)}
            />
          </div>

          <button
            id="start-scan-btn"
            className="btn btn-primary"
            onClick={handleScan}
            disabled={!target.trim() || loading}
            style={{ height: 46 }}
          >
            {loading ? '⏳ Wird gestartet...' : '🚀 Scan starten'}
          </button>
        </div>

        <div style={{ marginTop: 24 }}>
          <div className="card-title">Scan-Typ wählen</div>
          <div className="scan-profiles">
            {SCAN_PROFILES.map(sp => (
              <div
                key={sp.id}
                className={`profile-card ${selectedScan === sp.id ? 'selected' : ''}`}
                onClick={() => setSelectedScan(sp.id)}
              >
                <div className="profile-icon">{sp.icon}</div>
                <h4>{sp.name}</h4>
                <p>{sp.desc}</p>
              </div>
            ))}
          </div>
        </div>

        <div style={{ marginTop: 24 }}>
          <div className="card-title">Scan-Profil</div>
          <div style={{ display: 'flex', gap: 12 }}>
            {PROFILES.map(p => (
              <div
                key={p.id}
                className={`profile-card ${profile === p.id ? 'selected' : ''}`}
                onClick={() => setProfile(p.id)}
                style={{ flex: 1 }}
              >
                <h4>{p.name}</h4>
                <p>{p.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}

export default TargetInput
