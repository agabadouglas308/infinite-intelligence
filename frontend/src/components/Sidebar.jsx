import { NavLink } from 'react-router-dom'

const navigation = [
  { name: 'Dashboard', path: '/' },
  { name: 'Agents', path: '/agents' },
  { name: 'Approvals', path: '/approvals' },
  { name: 'Executions', path: '/executions' },
  { name: 'Audit Logs', path: '/audit' },
  { name: 'Policies', path: '/policies' },
]

function Sidebar() {
  return (
    <aside className="flex min-h-screen w-64 flex-col border-r border-slate-800 bg-slate-950">
      <div className="border-b border-slate-800 px-6 py-5">
        <h1 className="text-lg font-bold text-white">
          Infinite Intelligence
        </h1>

        <p className="mt-1 text-xs text-slate-500">
          AI Governance Platform
        </p>
      </div>

      <nav className="flex-1 space-y-1 p-4">
        {navigation.map((item) => (
          <NavLink
            key={item.path}
            to={item.path}
            className={({ isActive }) =>
              `block rounded-lg px-4 py-3 text-sm transition ${
                isActive
                  ? 'bg-slate-800 text-white'
                  : 'text-slate-400 hover:bg-slate-900 hover:text-white'
              }`
            }
          >
            {item.name}
          </NavLink>
        ))}
      </nav>

      <div className="border-t border-slate-800 p-4">
        <div className="flex items-center gap-2 text-xs text-emerald-400">
          <span className="h-2 w-2 rounded-full bg-emerald-400" />
          Governance Engine Online
        </div>
      </div>
    </aside>
  )
}

export default Sidebar