function Sidebar({ activePage, onNavigate, mockMode, connected }) {
  const navItems = [
    { id: 'dashboard', icon: '📊', label: 'Dashboard' },
    { id: 'scan', icon: '🎯', label: 'Neuer Scan' },
    { id: 'terminal', icon: '💻', label: 'Terminal' },
    { id: 'vulns', icon: '🛡️', label: 'Schwachstellen' },
    { id: 'bruteforce', icon: '🔑', label: 'Brute Force' },
    { id: 'report', icon: '📄', label: 'Test Report' },
  ]

  return (
    <aside className="sidebar">
      <div className="sidebar-logo">
        <div className="logo-icon">
          <img src="/images/logo.png" alt="WhiteHack Logo" />
        </div>
        <div>
          <h1>WhiteHack</h1>
          <span>Penetration Testing Platform</span>
        </div>
      </div>

      <nav className="sidebar-nav">
        {navItems.map(item => (
          <div
            key={item.id}
            className={`nav-item ${activePage === item.id ? 'active' : ''}`}
            onClick={() => onNavigate(item.id)}
          >
            <span className="nav-icon">{item.icon}</span>
            {item.label}
          </div>
        ))}
      </nav>

      <div className="sidebar-footer">
        <div className="mock-badge" style={{
          background: connected ? 'var(--green-glow)' : 'var(--red-glow)',
          borderColor: connected ? 'rgba(0,230,118,0.3)' : 'rgba(255,23,68,0.3)',
          color: connected ? 'var(--green)' : 'var(--red)',
          marginBottom: 8,
        }}>
          <span className="dot" style={{
            background: connected ? 'var(--green)' : 'var(--red)',
          }}></span>
          {connected ? 'Server verbunden' : 'Nicht verbunden'}
        </div>

        {mockMode && (
          <div className="mock-badge">
            <span className="dot"></span>
            Demo-Modus (Mock)
          </div>
        )}
      </div>
    </aside>
  )
}

export default Sidebar
