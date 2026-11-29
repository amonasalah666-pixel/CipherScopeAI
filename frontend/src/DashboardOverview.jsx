import {
  Activity,
  ArrowUpRight,
  BrainCircuit,
  Fingerprint,
  Globe,
  LockKeyhole,
  ShieldCheck,
  Zap,
} from "lucide-react";

import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
  LineChart,
  Line,
  CartesianGrid,
  XAxis,
  YAxis,
} from "recharts";

import "./DashboardOverview.css";

function DashboardOverview({
  totalOperations,
  mostUsedTool,
  pieData,
  chartColors,
  activityByDay,
  recentActivity,
  setActivePage,
}) {
  const modules = [
    {
      title: "Classical Cryptography",
      description: "Explore classical encryption algorithms",
      icon: LockKeyhole,
      color: "cyan",
    },
    {
      title: "AI Phishing Detector",
      description: "Analyze suspicious email content",
      icon: BrainCircuit,
      color: "violet",
    },
    {
      title: "Malicious URL Detection",
      description: "Inspect potentially harmful links",
      icon: Globe,
      color: "teal",
    },
    {
      title: "Password Security",
      description: "Evaluate password strength",
      icon: Fingerprint,
      color: "amber",
    },
  ];

  return (
    <div className="cs-overview">
      <section className="cs-hero">
        <div className="cs-hero-content">
          <div className="cs-kicker">
            <span className="cs-kicker-dot" />
            SECURITY INTELLIGENCE CENTER
          </div>

          <h1>
            See the signal.
            <br />
            <span>Secure the system.</span>
          </h1>

          <p>
            Your central workspace for cryptographic analysis,
            intelligent threat detection and security operations.
          </p>

          <button
            className="cs-primary-action"
            onClick={() => setActivePage("All Security Tools")}
          >
            Explore security tools
            <ArrowUpRight size={17} />
          </button>
        </div>

        <div className="cs-hero-visual" aria-hidden="true">
          <div className="cs-orbit cs-orbit-one" />
          <div className="cs-orbit cs-orbit-two" />
          <div className="cs-orbit cs-orbit-three" />
          <div className="cs-core">
            <ShieldCheck size={53} strokeWidth={1.25} />
          </div>
          <span className="cs-orbit-node node-one" />
          <span className="cs-orbit-node node-two" />
          <span className="cs-orbit-node node-three" />
          <span className="cs-orbit-node node-four" />
        </div>

        <div className="cs-hero-index">CS</div>
      </section>

      <section className="cs-section">
        <div className="cs-section-heading">
          <div>
            <span className="cs-section-label">SYSTEM OVERVIEW</span>
            <h2>Operational snapshot</h2>
          </div>
          <span className="cs-section-note">
            <span className="cs-live-indicator" />
            Local activity records
          </span>
        </div>

        <div className="cs-metrics">
          <article className="cs-metric cs-metric-featured">
            <div className="cs-metric-top">
              <span>Total operations</span>
              <Activity size={19} />
            </div>
            <strong>{totalOperations}</strong>
            <small>Recorded security operations</small>
            <div className="cs-metric-line" />
          </article>

          <article className="cs-metric">
            <div className="cs-metric-top">
              <span>Most used module</span>
              <Zap size={19} />
            </div>
            <strong className="cs-metric-name">
              {mostUsedTool?.value > 0 ? mostUsedTool.name : "—"}
            </strong>
            <small>
              {mostUsedTool?.value > 0
                ? `${mostUsedTool.value} recorded operations`
                : "No recorded usage yet"}
            </small>
          </article>

          <article className="cs-metric">
            <div className="cs-metric-top">
              <span>AI modules</span>
              <BrainCircuit size={19} />
            </div>
            <strong>02</strong>
            <small>Email and URL detection</small>
          </article>

          <article className="cs-metric">
            <div className="cs-metric-top">
              <span>Crypto toolkit</span>
              <LockKeyhole size={19} />
            </div>
            <strong>15+</strong>
            <small>Classical and modern tools</small>
          </article>
        </div>
      </section>

      <section className="cs-analytics-section">
        <div className="cs-section-heading">
          <div>
            <span className="cs-section-label">ACTIVITY INTELLIGENCE</span>
            <h2>Usage analytics</h2>
          </div>
          <span className="cs-section-note">Based on recorded activity</span>
        </div>

        <div className="cs-analytics-grid">
          <article className="cs-data-panel cs-distribution">
            <div className="cs-panel-heading">
              <div>
                <h3>Tool distribution</h3>
                <p>Operations by security module</p>
              </div>
              <span className="cs-panel-index">01</span>
            </div>

            {pieData.length === 0 ? (
              <div className="cs-empty">
                <Activity size={25} />
                <span>No usage data available yet</span>
              </div>
            ) : (
              <ResponsiveContainer width="100%" height={260}>
                <PieChart>
                  <Pie
                    data={pieData}
                    dataKey="value"
                    nameKey="name"
                    cx="50%"
                    cy="45%"
                    innerRadius={65}
                    outerRadius={92}
                    paddingAngle={4}
                    stroke="none"
                  >
                    {pieData.map((entry, index) => (
                      <Cell
                        key={entry.name}
                        fill={chartColors[index % chartColors.length]}
                      />
                    ))}
                  </Pie>
                  <Tooltip
                    contentStyle={{
                      background: "#101e2c",
                      border: "1px solid #29465a",
                      borderRadius: "8px",
                      color: "#edf6fa",
                    }}
                  />
                  <Legend
                    verticalAlign="bottom"
                    iconType="circle"
                    wrapperStyle={{ fontSize: "10px" }}
                  />
                </PieChart>
              </ResponsiveContainer>
            )}
          </article>

          <article className="cs-data-panel cs-timeline">
            <div className="cs-panel-heading">
              <div>
                <h3>Activity timeline</h3>
                <p>Daily recorded operations · 7 days</p>
              </div>
              <span className="cs-panel-index">02</span>
            </div>

            <ResponsiveContainer width="100%" height={260}>
              <LineChart
                data={activityByDay}
                margin={{ top: 15, right: 12, left: -18, bottom: 5 }}
              >
                <CartesianGrid
                  stroke="#24384a"
                  strokeDasharray="3 5"
                  vertical={false}
                />
                <XAxis
                  dataKey="day"
                  stroke="#8298aa"
                  tick={{ fontSize: 10 }}
                  axisLine={false}
                  tickLine={false}
                />
                <YAxis
                  stroke="#8298aa"
                  allowDecimals={false}
                  tick={{ fontSize: 10 }}
                  axisLine={false}
                  tickLine={false}
                />
                <Tooltip
                  contentStyle={{
                    background: "#101e2c",
                    border: "1px solid #29465a",
                    borderRadius: "8px",
                    color: "#edf6fa",
                  }}
                />
                <Line
                  type="monotone"
                  dataKey="operations"
                  name="Operations"
                  stroke="#55d9e8"
                  strokeWidth={2.5}
                  dot={{ r: 3, fill: "#55d9e8" }}
                  activeDot={{ r: 6 }}
                />
              </LineChart>
            </ResponsiveContainer>
          </article>
        </div>
      </section>

      <section className="cs-lower-grid">
        <article className="cs-data-panel cs-modules-panel">
          <div className="cs-panel-heading">
            <div>
              <span className="cs-section-label">WORKSPACE</span>
              <h3>Security modules</h3>
              <p>Choose a module to start an operation</p>
            </div>
            <button
              className="cs-text-action"
              onClick={() => setActivePage("All Security Tools")}
            >
              All tools <ArrowUpRight size={15} />
            </button>
          </div>

          <div className="cs-module-list">
            {modules.map((module, index) => {
              const Icon = module.icon;
              return (
                <button
                  className="cs-module"
                  key={module.title}
                  onClick={() => setActivePage(module.title)}
                >
                  <span className={`cs-module-icon ${module.color}`}>
                    <Icon size={20} />
                  </span>
                  <span className="cs-module-copy">
                    <strong>{module.title}</strong>
                    <small>{module.description}</small>
                  </span>
                  <span className="cs-module-number">
                    0{index + 1}
                  </span>
                  <ArrowUpRight className="cs-module-arrow" size={17} />
                </button>
              );
            })}
          </div>
        </article>

        <article className="cs-data-panel cs-activity-panel">
          <div className="cs-panel-heading">
            <div>
              <span className="cs-section-label">OPERATION LOG</span>
              <h3>Recent activity</h3>
              <p>Latest successful recorded operations</p>
            </div>
            <Activity size={19} />
          </div>

          <div className="cs-activity-list">
            {recentActivity.length === 0 ? (
              <div className="cs-empty cs-activity-empty">
                <Activity size={25} />
                <strong>No activity recorded</strong>
                <span>Use a security module to see operations here.</span>
              </div>
            ) : (
              recentActivity.slice(0, 6).map((item, index) => (
                <div className="cs-activity-row" key={item.id}>
                  <span className="cs-activity-marker">
                    <ShieldCheck size={16} />
                  </span>
                  <div className="cs-activity-copy">
                    <strong>{item.title}</strong>
                    <span>{item.category}</span>
                    <small>
                      {new Date(item.time).toLocaleString()}
                    </small>
                  </div>
                  <span className="cs-activity-number">
                    {String(index + 1).padStart(2, "0")}
                  </span>
                </div>
              ))
            )}
          </div>
        </article>
      </section>

      <footer className="cs-overview-footer">
        <span>CIPHERSCOPE AI / SECURITY INTELLIGENCE</span>
        <span>Academic security analysis platform · 2026</span>
      </footer>
    </div>
  );
}

export default DashboardOverview;
