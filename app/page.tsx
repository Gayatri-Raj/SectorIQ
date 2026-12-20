"use client";

import { useState } from "react";
import dynamic from "next/dynamic";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

const Plot = dynamic(() => import("react-plotly.js"), { ssr: false });
import {
  Activity, ArrowUpRight, BarChart3, Bell, BookOpen, ChevronDown, ChevronRight,
  CircleHelp, FileText, Globe2, Layers3, Menu, Search, Settings2, Sparkles,
  TrendingUp, UploadCloud, X
} from "lucide-react";

type Workspace = "research" | "quant";
type ResultTab = "Summary" | "Visualizations" | "Key Insights" | "Report";

const resultTabs: ResultTab[] = ["Summary", "Visualizations", "Key Insights", "Report"];

export default function Home() {
  const [workspace, setWorkspace] = useState<Workspace>("research");
  const [activeTab, setActiveTab] = useState<ResultTab>("Summary");
  const [query, setQuery] = useState("");
  const [mobileNav, setMobileNav] = useState(false);
  const [fileName, setFileName] = useState("");
  const [selectedFile, setSelectedFile] = useState<File | null>(null);
  const [datasetPreview, setDatasetPreview] = useState<any>(null);
  const [timeColumn, setTimeColumn] = useState("");
  const [categoryColumn, setCategoryColumn] = useState("");
  const [valueColumn, setValueColumn] = useState("");
  const [totalColumn, setTotalColumn] = useState("");
  const [quantResult, setQuantResult] = useState<any>(null);
  const [quantLoading, setQuantLoading] = useState(false);
  const [quantError, setQuantError] = useState("");
  const [researchResult, setResearchResult] = useState<{report:string; execution_trace: Array<{type:string;tool:string;arguments?:Record<string,unknown>}>} | null>(null);
  const [researchLoading, setResearchLoading] = useState(false);
  const [researchError, setResearchError] = useState("");
  const apiBase = (process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000").replace(/\/$/, "");

  async function submitResearch() {
    if (!query.trim()) return;
    setResearchLoading(true); setResearchError(""); setResearchResult(null);
    try {
      const response = await fetch(`${apiBase}/api/research`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ query: query.trim() }) });
      const payload = await response.json();
      if (!response.ok) throw new Error(payload.detail || "Research request failed.");
      setResearchResult(payload);
    } catch (error) { setResearchError(error instanceof Error ? error.message : "Unable to reach the SectorIQ API."); }
    finally { setResearchLoading(false); }
  }

  async function previewDataset(file: File | null) {
    setSelectedFile(file); setDatasetPreview(null); setQuantResult(null); setQuantError(""); setFileName(file?.name || "");
    if (!file) return;
    const body = new FormData(); body.append("file", file);
    try { const response = await fetch(`${apiBase}/api/preview`, { method: "POST", body }); const payload = await response.json(); if (!response.ok) throw new Error(payload.detail || "Could not read this dataset."); setDatasetPreview(payload); const numeric = payload.numeric_columns || []; const cols = payload.columns || []; setTimeColumn(cols.some((c:string)=>/year|date|period|quarter/i.test(c)) ? cols.find((c:string)=>/year|date|period|quarter/i.test(c)) : ""); setCategoryColumn(cols.find((c:string)=>!numeric.includes(c)) || ""); setValueColumn(numeric[0] || ""); setTotalColumn(""); } catch(error) { setQuantError(error instanceof Error ? error.message : "Unable to preview dataset."); }
  }

  async function runQuantAnalysis() {
    if (!selectedFile || !valueColumn) return; setQuantLoading(true); setQuantError(""); setQuantResult(null);
    const body = new FormData(); body.append("file", selectedFile); body.append("time_column", timeColumn); body.append("category_column", categoryColumn); body.append("value_column", valueColumn); body.append("total_column", totalColumn);
    try { const response = await fetch(`${apiBase}/api/analyze`, { method: "POST", body }); const payload = await response.json(); if (!response.ok) throw new Error(payload.detail || "Analysis failed."); setQuantResult(payload); } catch(error) { setQuantError(error instanceof Error ? error.message : "Unable to analyse dataset."); } finally { setQuantLoading(false); }
  }

  async function downloadReport() {
    if (!researchResult?.report) return;
    const response = await fetch(`${apiBase}/api/reports/research.pdf`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ report: researchResult.report }) });
    if (!response.ok) { setResearchError("PDF export failed. Please try again."); return; }
    const blob = await response.blob(); const url = URL.createObjectURL(blob);
    const link = document.createElement("a"); link.href = url; link.download = "SectorIQ_Research_Report.pdf"; link.click(); URL.revokeObjectURL(url);
  }

  return (
    <main className="app-shell">
      <aside className={`sidebar ${mobileNav ? "sidebar-open" : ""}`}>
        <div className="brand">
          <div className="brand-mark"><Globe2 size={21} /></div>
          <div><div className="brand-name">Sector<span>IQ</span></div><div className="brand-caption">GLOBAL INTELLIGENCE</div></div>
          <button className="mobile-close" onClick={() => setMobileNav(false)} aria-label="Close navigation"><X size={18} /></button>
        </div>

        <div className="workspace-label">WORKSPACE</div>
        <button className={`nav-item ${workspace === "research" ? "active" : ""}`} onClick={() => { setWorkspace("research"); setMobileNav(false); }}>
          <Search size={18} /><span>Sector Research</span>{workspace === "research" && <span className="nav-dot" />}
        </button>
        <button className={`nav-item ${workspace === "quant" ? "active" : ""}`} onClick={() => { setWorkspace("quant"); setMobileNav(false); }}>
          <BarChart3 size={18} /><span>Quantitative Analysis</span>{workspace === "quant" && <span className="nav-dot" />}
        </button>

        <div className="sidebar-divider" />
        <div className="workspace-label">YOUR WORK</div>
        <div className="nav-item muted"><BookOpen size={18} /><span>Research library</span><span className="soon">SOON</span></div>
        <div className="nav-item muted"><Layers3 size={18} /><span>Saved analyses</span><span className="soon">SOON</span></div>

        <div className="sidebar-bottom">
          <div className="help-card"><div className="help-icon"><CircleHelp size={17} /></div><div><strong>Need a hand?</strong><p>Explore how SectorIQ works.</p></div><ChevronRight size={16} /></div>
          <div className="profile-row"><div className="profile-avatar">S</div><div><strong>SectorIQ</strong><p>Research workspace</p></div><Settings2 size={17} /></div>
        </div>
      </aside>

      {mobileNav && <button className="mobile-scrim" onClick={() => setMobileNav(false)} aria-label="Close menu" />}
      <section className="main-panel">
        <header className="topbar">
          <button className="mobile-menu" onClick={() => setMobileNav(true)} aria-label="Open navigation"><Menu size={20} /></button>
          <div className="breadcrumbs">Workspace <ChevronRight size={14} /> <strong>{workspace === "research" ? "Sector Research" : "Quantitative Analysis"}</strong></div>
          <div className="topbar-right"><span className="system-status"><i /> Systems operational</span><button className="icon-button" aria-label="Notifications"><Bell size={18} /></button><div className="top-avatar">S</div></div>
        </header>

        <div className="content-wrap">
          <section className="hero">
            <div className="hero-pattern" />
            <div className="hero-copy"><div className="eyebrow"><span className="eyebrow-line" /> INTELLIGENCE, IN CONTEXT</div><h1>See the bigger picture.<br /><em>Understand every sector.</em></h1><p>Bring together market signals, industry research, and data-driven perspectives — all in one place.</p></div>
            <div className="hero-graphic"><div className="orbit orbit-one" /><div className="orbit orbit-two" /><div className="globe-core"><Globe2 size={54} strokeWidth={1.1} /></div><span className="orbit-node node-a" /><span className="orbit-node node-b" /><span className="orbit-node node-c" /></div>
            <div className="hero-foot"><span><Sparkles size={14} /> AI-powered sector intelligence</span><span>RESEARCH · ANALYSIS · INSIGHT</span></div>
          </section>

          <div className="page-heading"><div><div className="section-kicker">{workspace === "research" ? "DISCOVER & UNDERSTAND" : "MEASURE & COMPARE"}</div><h2>{workspace === "research" ? "Sector research" : "Quantitative analysis"}</h2><p>{workspace === "research" ? "Explore industries with evidence-backed AI research." : "Turn structured datasets into meaningful market insights."}</p></div><button className="date-chip"><Activity size={15} /> Live workspace <ChevronDown size={14} /></button></div>

          {workspace === "research" ? (
            <div className="research-grid">
              <section className="surface request-card">
                <div className="surface-heading"><div className="surface-icon blue"><Search size={18} /></div><div><h3>Research brief</h3><p>Define the sector question you want to explore.</p></div></div>
                <label className="field-label" htmlFor="research-query">RESEARCH OBJECTIVE</label>
                <textarea id="research-query" value={query} onChange={e => setQuery(e.target.value)} placeholder="e.g. Analyse the global semiconductor industry, focusing on market size, growth drivers, competitive landscape, and emerging trends..." />
                <div className="prompt-hint"><Sparkles size={14} /> Be specific about geography, timeframe, and the questions that matter.</div>
                <div className="field-footer"><span><span className="live-dot" /> Research agent ready</span><span>{query.length}/2,000</span></div>
                <button className="primary-button" disabled={!query.trim() || researchLoading} onClick={submitResearch}><Sparkles size={16} /> {researchLoading ? "Researching..." : "Generate research"} <ArrowUpRight size={16} /></button>
                {researchError && <p className="error-message">{researchError}</p>}
                <div className="example-block"><div className="field-label">TRY AN EXAMPLE</div><button onClick={() => setQuery("Analyse the global renewable energy sector, including market size, growth outlook, key players, policy developments, and investment trends.")}>Global renewable energy outlook <ArrowUpRight size={13} /></button><button onClick={() => setQuery("Assess the global healthcare industry, focusing on digital health adoption, major market segments, growth drivers, and risks.")}>Healthcare industry landscape <ArrowUpRight size={13} /></button></div>
              </section>

              <section className="surface output-card">
                <div className="output-top"><div><div className="field-label">RESEARCH OUTPUT</div><h3>{researchResult ? "Your intelligence brief" : "Your intelligence brief"}</h3></div><span className="draft-tag">{researchLoading ? "IN PROGRESS" : researchResult ? "REPORT READY" : "AWAITING INPUT"}</span></div>
                {researchResult ? <div className="report-content"><div className="result-tabs">{resultTabs.map(tab => <button key={tab} className={activeTab === tab ? "selected" : ""} onClick={() => setActiveTab(tab)}>{tab}</button>)}</div>{activeTab === "Summary" || activeTab === "Report" ? <article className="markdown-report"><ReactMarkdown remarkPlugins={[remarkGfm]}>{researchResult.report}</ReactMarkdown></article> : activeTab === "Key Insights" ? <div className="trace-list">{researchResult.execution_trace.map((step, index) => <div key={index}><strong>{step.type}: {step.tool}</strong><p>{step.arguments ? JSON.stringify(step.arguments) : "Tool completed."}</p></div>)}</div> : <p className="report-placeholder">Visualizations returned by the research agent will be displayed here when available.</p>}<button className="download-button" onClick={downloadReport}><FileText size={15}/> Download report as PDF</button></div> : <div className="empty-output"><div className="empty-illustration"><div className="empty-ring ring-one" /><div className="empty-ring ring-two" /><FileText size={30} /></div><h3>{researchLoading ? "Research is underway" : "Your report will appear here"}</h3><p>Submit a research objective to generate a structured sector intelligence report, backed by web research and your indexed documents.</p><div className="output-features"><span><Search size={14} /> Web research</span><span><BookOpen size={14} /> Document evidence</span><span><TrendingUp size={14} /> Market insights</span></div></div>}
                {!researchResult && <div className="result-tabs">{resultTabs.map(tab => <button key={tab} className={activeTab === tab ? "selected" : ""} onClick={() => setActiveTab(tab)}>{tab}</button>)}</div>}
              </section>
            </div>
          ) : (
            <section className="surface quant-card">
              <div className="surface-heading"><div className="surface-icon violet"><BarChart3 size={18} /></div><div><h3>Dataset analysis</h3><p>Upload a CSV or Excel file to profile, measure, and compare market data.</p></div></div>
              <label className="upload-zone"><input type="file" accept=".csv,.xlsx,.xls" onChange={e => previewDataset(e.target.files?.[0] || null)} /><UploadCloud size={28} /><strong>{fileName || "Drop your dataset here, or browse files"}</strong><span>CSV, XLS, XLSX · Maximum 15 MB</span></label>
              {quantError && <p className="error-message">{quantError}</p>}
              {datasetPreview && <div className="dataset-config">
                <div className="dataset-meta">{datasetPreview.rows.toLocaleString()} rows · {datasetPreview.columns.length} columns</div>
                <h4>Map your dataset columns</h4>
                <div className="mapping-grid">
                  <label>Time / Period<select value={timeColumn} onChange={e=>setTimeColumn(e.target.value)}><option value="">Not selected</option>{datasetPreview.columns.map((c:string)=><option key={c} value={c}>{c}</option>)}</select></label>
                  <label>Category / Entity<select value={categoryColumn} onChange={e=>setCategoryColumn(e.target.value)}><option value="">Not selected</option>{datasetPreview.columns.map((c:string)=><option key={c} value={c}>{c}</option>)}</select></label>
                  <label>Numeric value *<select value={valueColumn} onChange={e=>setValueColumn(e.target.value)}><option value="">Select numeric column</option>{datasetPreview.numeric_columns.map((c:string)=><option key={c} value={c}>{c}</option>)}</select></label>
                  <label>Total market value<select value={totalColumn} onChange={e=>setTotalColumn(e.target.value)}><option value="">Not selected</option>{datasetPreview.numeric_columns.filter((c:string)=>c!==valueColumn).map((c:string)=><option key={c} value={c}>{c}</option>)}</select></label>
                </div>
                <div className="preview-table"><strong>Dataset preview</strong><pre>{JSON.stringify(datasetPreview.preview,null,2)}</pre></div>
                <button className="primary-button" disabled={!valueColumn || quantLoading} onClick={runQuantAnalysis}><BarChart3 size={16}/>{quantLoading ? "Analysing dataset..." : "Run quantitative analysis"}<ArrowUpRight size={16}/></button>
              </div>}
              {quantResult && <div className="quant-results">
                <div className="analysis-heading"><div><h3>Analysis results</h3><p>{quantResult.row_count} records · {quantResult.column_count} columns</p></div><span className="draft-tag">COMPLETE</span></div>
                <div className="metric-grid">
                  <div><span>Records</span><strong>{quantResult.row_count}</strong></div>
                  <div><span>Growth rate</span><strong>{quantResult.metrics?.growth_rate == null ? "—" : `${quantResult.metrics.growth_rate}%`}</strong></div>
                  <div><span>CAGR</span><strong>{quantResult.metrics?.cagr == null ? "—" : `${quantResult.metrics.cagr}%`}</strong></div>
                </div>
                <h4>Summary</h4><pre>{JSON.stringify(quantResult.summary,null,2)}</pre>
                {Object.entries(quantResult.charts || {}).map(([name,figure]:[string,any])=><div className="plot-card" key={name}><h4>{name.replaceAll("_"," ")}</h4><Plot data={figure.data || []} layout={{...figure.layout,autosize:true,margin:{l:48,r:20,t:35,b:45}}} config={{responsive:true,displaylogo:false}} useResizeHandler style={{width:"100%",height:"360px"}} /></div>)}
                <h4>Data preview</h4><div className="preview-table"><pre>{JSON.stringify(quantResult.preview,null,2)}</pre></div>
              </div>}
            </section>
          )}

          <footer className="footer"><span>SECTORIQ <span className="footer-sep">/</span> GLOBAL SECTOR INTELLIGENCE</span><span>Built for clearer decisions <span className="footer-sep">·</span> v1.0</span></footer>
        </div>
      </section>
    </main>
  );
}
