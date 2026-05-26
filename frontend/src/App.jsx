import React, { useState, useEffect } from 'react';
import './App.css';
import logo from './assets/logo.png';

function App() {
  // Core state management
  const [opportunities, setOpportunities] = useState();
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  // Filter state management
  const [searchFilter, setSearchFilter] = useState('');
  const [portalFilter, setPortalFilter] = useState('');
  const [locationFilter, setLocationFilter] = useState('');
  const [minSalaryFilter, setMinSalaryFilter] = useState('');
  const [languageFilter, setLanguageFilter] = useState('');
  const [aiProofFilter, setAiProofFilter] = useState('');

  // Chat interface state management
  const [chatInput, setChatInput] = useState('');
  const [chatResponse, setChatResponse] = useState(null);
  const [isChatLoading, setIsChatLoading] = useState(false);

  // Dark mode state management - Default to True
  const [isDarkMode, setIsDarkMode] = useState(true);

  useEffect(() => {
    if (isDarkMode) {
      document.body.classList.add('dark-mode');
    } else {
      document.body.classList.remove('dark-mode');
    }
  }, [isDarkMode]);

  // API Base Configuration
  const API_BASE = 'http://localhost:5000/api';

  useEffect(() => {
    fetch(`${API_BASE}/opportunities`)
      .then(response => {
        if (!response.ok) throw new Error(`HTTP Status: ${response.status}`);
        return response.json();
      })
      .then(result => {
        setOpportunities(result.data);
        setLoading(false);
      })
      .catch(err => {
        console.error('Data ingestion failure:', err);
        setError('Failed to establish connection with the backend service.');
        setLoading(false);
      });
  }, []);

  // Handle Conversational Matching Submission
  const handleChatSubmit = (e) => {
    e.preventDefault();
    if (!chatInput.trim()) return;
    
    setIsChatLoading(true);
    fetch(`${API_BASE}/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ prompt: chatInput })
    })
    .then(res => res.json())
    .then(data => {
      setChatResponse(data);
      setIsChatLoading(false);
    })
    .catch(err => {
      console.error(err);
      setIsChatLoading(false);
    });
  };

  if (loading) return <div className="system-status"><h2>Initializing Aggregator...</h2><p>Translating Danish data and mapping AMU competencies.</p></div>;
  if (error) return <div className="system-error">System Error: {error}</div>;

  // Execute multifaceted filtering logic
  const filteredOpportunities = opportunities?.filter((opp) => {
    const meta = opp.job_metadata;
    const lowerSearch = searchFilter.toLowerCase();
    const matchesSearch = searchFilter === '' || 
                          meta.title.toLowerCase().includes(lowerSearch) || 
                          (meta.description_en && meta.description_en.toLowerCase().includes(lowerSearch)) ||
                          meta.required_skills.some(skill => skill.toLowerCase().includes(lowerSearch));
                          
    const matchesPortal = portalFilter === '' || meta.source_portal === portalFilter;
    const matchesLocation = locationFilter === '' || meta.location.toLowerCase().includes(locationFilter.toLowerCase());
    
    // New Filters
    const matchesSalary = minSalaryFilter === '' || (meta.salary_dkk && meta.salary_dkk >= parseInt(minSalaryFilter, 10));
    
    // Language
    const matchesLanguage = languageFilter === '' || meta.required_skills.includes(languageFilter);
    
    // AI Proof
    const isAiProofRequired = aiProofFilter === 'true';
    const finalAiProof = aiProofFilter === '' ? true : (aiProofFilter === 'true' ? meta.is_ai_proof === true : meta.is_ai_proof === false);

    return matchesSearch && matchesPortal && matchesLocation && matchesSalary && matchesLanguage && finalAiProof;
  }) || [];

  return (
    <div className="aggregator-dashboard">
      <header className="dashboard-header">
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: '15px' }}>
            <img src={logo} alt="NicheFinder Logo" className="site-logo" style={{ maxHeight: '80px', borderRadius: '10px' }} />
            <h1>NicheFinder</h1>
        </div>
        <p>Dynamic Aggregation, Translation, and AI-Powered Skill-Matching</p>
        <button onClick={() => setIsDarkMode(!isDarkMode)} className="theme-toggle">
          {isDarkMode ? '☀️ Light Mode' : '🌙 Dark Mode'}
        </button>
      </header>
      
      {/* Conversational AI Matching Interface */}
      <section className="chat-interface">
        <h2>AI Profile Matching</h2>
        <p>Tell us about your skills and experience, and we will find the best fitting job roles.</p>
        <form onSubmit={handleChatSubmit} className="chat-form">
          <input 
            type="text" 
            placeholder="e.g. I have 3 years of experience with Python and Docker..."
            value={chatInput}
            onChange={(e) => setChatInput(e.target.value)}
            className="chat-input"
          />
          <button type="submit" className="chat-btn" disabled={isChatLoading}>
            {isChatLoading ? 'Analyzing...' : 'Match Me'}
          </button>
        </form>
        {chatResponse && (
          <div className="chat-response-card">
            <p className="ai-reply"><strong>Assistant:</strong> {chatResponse.reply}</p>
            {chatResponse.matches && chatResponse.matches.length > 0 && (
              <ul className="ai-matches">
                {chatResponse.matches.map((m, idx) => (
                  <li key={idx}>⭐ {m.title} at {m.company} (Portal: {m.portal})</li>
                ))}
              </ul>
            )}
          </div>
        )}
      </section>

      {/* Advanced Filtering Interface */}
      <section className="filter-controls" style={{ flexWrap: 'wrap' }}>
        <input 
          type="text" 
          placeholder="Filter by Job Title or Skill..." 
          value={searchFilter} 
          onChange={(e) => setSearchFilter(e.target.value)} 
          className="filter-input"
        />
        <select value={portalFilter} onChange={(e) => setPortalFilter(e.target.value)} className="filter-select">
          <option value="">All Portals</option>
          <option value="Jobindex">Jobindex</option>
          <option value="JobNet">JobNet</option>
          <option value="Workindenmark">Workindenmark</option>
        </select>
        <select value={locationFilter} onChange={(e) => setLocationFilter(e.target.value)} className="filter-select">
          <option value="">All Locations</option>
          <option value="Copenhagen">Copenhagen</option>
          <option value="Aarhus">Aarhus</option>
          <option value="Aalborg">Aalborg</option>
          <option value="Odense">Odense</option>
          <option value="Billund">Billund</option>
        </select>
        <select value={languageFilter} onChange={(e) => setLanguageFilter(e.target.value)} className="filter-select">
          <option value="">Any Language</option>
          <option value="English">English Required</option>
          <option value="Danish">Danish Required</option>
        </select>
        <select value={aiProofFilter} onChange={(e) => setAiProofFilter(e.target.value)} className="filter-select">
          <option value="">All Job Types</option>
          <option value="true">Only AI-Proof (Physical/Manual)</option>
          <option value="false">Digital / Abstract Jobs</option>
        </select>
        <input 
          type="number" 
          placeholder="Min Salary (DKK)" 
          value={minSalaryFilter} 
          onChange={(e) => setMinSalaryFilter(e.target.value)} 
          className="filter-input"
        />
      </section>
      
      {/* Opportunity Data Feed */}
      <main className="opportunity-feed">
        <p className="results-count">Showing {filteredOpportunities.length} structured opportunities.</p>
        
        {filteredOpportunities.map((opp) => (
          <article key={opp.job_metadata.id} className="job-entity-card">
            <div className="job-header-section">
              <h2 className="job-title">{opp.job_metadata.title}</h2>
              <span className="source-badge">{opp.job_metadata.source_portal}</span>
            </div>
            
            <div className="corporate-metadata">
              <strong>{opp.job_metadata.company}</strong> | Location: {opp.job_metadata.location} 
              {opp.job_metadata.salary_dkk && (<span> | <strong>Salary: {opp.job_metadata.salary_dkk.toLocaleString()} DKK/month</strong></span>)}
            </div>
            
            {/* Translated Output Presentation */}
            <div className="translation-block">
              <p className="job-description"><strong>Translated (EN):</strong> {opp.job_metadata.description_en}</p>
              <p className="job-description-original"><em>Original (DA): {opp.job_metadata.description_da}</em></p>
              <p style={{ marginTop: '10px' }}>
                <strong style={{ color: opp.job_metadata.is_ai_proof ? '#27ae60' : '#e67e22' }}>
                  {opp.job_metadata.is_ai_proof ? '🛡️ AI-Proof (Manual/Physical Role)' : '💻 Digital Role (Subject to AI Automation)'}
                </strong>
              </p>
            </div>
            
            <div className="competency-requirements">
              <h3>Required Baseline Competencies:</h3>
              <div className="skill-tags">
                {opp.job_metadata.required_skills.map((skill, idx) => (
                  <span key={idx} className="tag tag-required">{skill}</span>
                ))}
              </div>
            </div>

            {/* Correlated AMU courses with live external links */}
            {opp.upskilling_pathways.length > 0 ? (
              <div className="educational-pathways">
                <h3>Recommended Upskilling & Education Pathways</h3>
                <div className="course-grid">
                  {opp.upskilling_pathways.map((course) => (
                    <div key={course.course_id} className="course-card">
                      <h4 className="course-title">
                        <a href={course.url} target="_blank" rel="noopener noreferrer">{course.course_name}</a>
                      </h4>
                      <p className="course-provider">Provider: {course.provider}</p>
                      <p className="course-duration">Duration: {course.duration_weeks < 52 ? `${course.duration_weeks} weeks` : `${(course.duration_weeks / 52).toFixed(1)} years`}</p>
                      {course.price_dkk > 0 ? (
                        <p className="course-price">Cost: <strong>{course.price_dkk.toLocaleString()} DKK</strong></p>
                      ) : (
                        <p className="course-price">Cost: <strong>Free (Public Education)</strong></p>
                      )}
                      
                      {/* ROI Calculation */}
                      {course.price_dkk > 0 && opp.job_metadata.salary_dkk && (
                        <div className="course-roi">
                          <strong>📈 Return on Investment:</strong>
                          <p>Course pays off in <strong>{(course.price_dkk / opp.job_metadata.salary_dkk).toFixed(2)} months</strong> of salary!</p>
                        </div>
                      )}

                      <div className="acquired-skills">
                        <strong>Targeted Competencies Acquired:</strong>
                        <div className="skill-tags">
                          {course.relevant_skills_acquired.map((skill, idx) => (
                            <span key={idx} className="tag tag-acquired">{skill}</span>
                          ))}
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            ) : (
              <div className="no-pathways">
                <p>No immediate upskilling pathways identified for these specific competencies.</p>
              </div>
            )}
          </article>
        ))}
      </main>
    </div>
  );
}

export default App;
