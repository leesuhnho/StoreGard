import Link from "next/link";

const setupItems = [
  {
    label: "프론트엔드",
    status: "진행 중",
    detail: "Next.js App Router 기본 화면 준비",
  },
  {
    label: "백엔드",
    status: "준비됨",
    detail: "FastAPI health check 엔드포인트 생성",
  },
  {
    label: "데이터 저장소",
    status: "대기",
    detail: "PostgreSQL, Redis, Celery는 Docker Compose 단계에서 연결",
  },
];

const riskStatusItems = [
  { label: "정상", value: "0", tone: "normal" },
  { label: "주의", value: "0", tone: "caution" },
  { label: "위험", value: "0", tone: "risk" },
  { label: "확인 필요", value: "0", tone: "check" },
];

export default function HomePage() {
  const apiBaseUrl = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";

  return (
    <main className="app-shell">
      <aside className="sidebar" aria-label="주요 메뉴">
        <div className="brand">
          <span className="brand-mark" aria-hidden="true" />
          <div>
            <strong>StoreGard</strong>
            <span>Risk SaaS</span>
          </div>
        </div>

        <nav className="nav-list" aria-label="워크스페이스 메뉴">
          <Link aria-current="page" href="/">
            홈
          </Link>
          <Link href="/">분석</Link>
          <Link href="/">매장</Link>
          <Link href="/">리포트</Link>
        </nav>
      </aside>

      <section className="workspace">
        <header className="topbar">
          <div>
            <span className="eyebrow">Local setup</span>
            <h1>위생·인허가 리스크 관리</h1>
          </div>
          <div className="api-pill">API {apiBaseUrl}</div>
        </header>

        <section className="summary-grid" aria-label="리스크 상태 요약">
          {riskStatusItems.map((item) => (
            <article className={`summary-card ${item.tone}`} key={item.label}>
              <span>{item.label}</span>
              <strong>{item.value}</strong>
            </article>
          ))}
        </section>

        <section className="content-grid">
          <article className="panel">
            <div className="panel-heading">
              <span className="eyebrow">Foundation</span>
              <h2>개발 기반 상태</h2>
            </div>

            <div className="setup-list">
              {setupItems.map((item) => (
                <div className="setup-row" key={item.label}>
                  <div>
                    <strong>{item.label}</strong>
                    <span>{item.detail}</span>
                  </div>
                  <em>{item.status}</em>
                </div>
              ))}
            </div>
          </article>

          <article className="panel">
            <div className="panel-heading">
              <span className="eyebrow">Next step</span>
              <h2>로컬 실행 기준</h2>
            </div>

            <dl className="runtime-list">
              <div>
                <dt>프론트엔드</dt>
                <dd>http://localhost:3000</dd>
              </div>
              <div>
                <dt>백엔드</dt>
                <dd>http://localhost:8000/health</dd>
              </div>
              <div>
                <dt>환경변수</dt>
                <dd>.env.example 기준</dd>
              </div>
            </dl>
          </article>
        </section>
      </section>
    </main>
  );
}
