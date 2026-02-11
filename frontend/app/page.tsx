'use client'

import React from 'react'
import Link from 'next/link'
import { useAuth } from './context/AuthContext'
import backgroundimage from './images/Gemini_Generated_Image_1hagbf1hagbf1hag.png'

const Home = () => {
  const { isAuthenticated } = useAuth()


  return (
    <div className="home" id='root'>
      <section className="hero" style={{backgroundImage:`url(${backgroundimage.src})`, width:"100vw", backgroundSize:"cover", backgroundPosition:"center",}}>
        <div className="hero-content" >
          <h1>Chart Your Academic Future with Confidence</h1>
          <p><b>#. </b>VidyaPath AI uses artificial intelligence to provide personalized career recommendations based on your academic performance, interests, and skills.</p>
          <p><b>#. </b>It also used to predict (NEET , IIT) college Based on Rank </p>
          <div className="hero-actions">
            {isAuthenticated ? (
              <div style={{gap:"15px" , display:"flex"}}>
              <Link href="/dashboard" className="btn-primary">Start Prediction</Link>

              <Link href="/Recomendation" className="btn-primary">Start Recomendation</Link>
              </div>
            ) : (
              <>
                <Link href="/register" className="btn-primary">Get Started</Link>
                <Link href="/login" className="btn-secondary">Login</Link>
              </>
            )}
          </div>
        </div>
       
      </section>

      <section className="features">
        <h2>How VidyaPath AI Helps You</h2>
        <div className="features-grid">
          <div className="feature-card">
            <div className="feature-icon">📊</div>
            <h3>Academic Analysis</h3>
            <p>Analyze your subject-wise performance to identify strengths and weaknesses.</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">🧠</div>
            <h3>Psychometric Assessment</h3>
            <p>Discover your aptitudes, interests, and personality traits through scientific assessments.</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">🎯</div>
            <h3>Personalized Recommendations</h3>
            <p>Get AI-powered recommendations for streams, courses, and careers that match your profile.</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">🛣️</div>
            <h3>Pathway Planning</h3>
            <p>Visualize your academic journey and explore different career pathways.</p>
          </div>
          <div className="feature-card">
            <div className="feature-icon">🛣️</div>
            <h3>predict College</h3>
            <p>Get possible College based on your Jee mains and jee advance rank .</p>
          </div>
        </div>
         
      </section>

      <section className="for-students">
        <h2>For Students</h2>
        <div className="student-benefits">
          <div className="benefit">
            <h3>Class 10 Students</h3>
            <ul>
              <li>Choose streams that align with top college programs</li>
              <li>Assess your potential for competitive exams like JEE</li>
              <li>Plan your academic path for better college admissions</li>
            </ul>
          </div>
          <div className="benefit">
            <h3>Class 12 Students</h3>
            <ul>
              <li>Predict admission chances to IITs, NITs, and other colleges based on JEE ranks</li>
              <li>Compare colleges and branches with your predicted success rates</li>
              <li>Get personalized recommendations for college and course selection</li>
            </ul>
          </div>
          
        </div>
      </section>

      <section className="for-parents">
        <h2>For Parents</h2>
        <div className="parent-content">
          <div className="parent-text">
            <p>Support your child's career decisions with data-driven insights and recommendations.</p>
            <ul>
              <li>Monitor your child's academic progress</li>
              <li>Understand their strengths and interests</li>
              <li>Explore suitable career options together</li>
              <li>Access expert guidance and resources</li>
            </ul>
            <Link href="/register?user_type=parent" className="btn-primary">Create Parent Account</Link>
          </div>
          <div className="parent-image">
            {/* <img src='/parent-guidance.webp' alt="Parent Support" /> */}
          </div>
        </div>
      </section>

      <section className="testimonials">
        <h2>What Students Say</h2>
        <div className="testimonial-cards">
          <div className="testimonial-card">
            <div className="testimonial-text">
              "VidyaPath AI helped me choose the Science stream with confidence. The recommendations were spot on!"
            </div>
            <div className="testimonial-author">
              <strong>Rahul</strong>
            </div>
          </div>
          <div className="testimonial-card">
            <div className="testimonial-text">
              "I was confused between Engineering and Medicine. The AI analysis showed me which path suited me better."
            </div>
            <div className="testimonial-author">
              <strong>Priya</strong>
            </div>
          </div>
          <div className="testimonial-card">
            <div className="testimonial-text">
              "As a parent, I found the platform extremely helpful in understanding my child's potential and guiding them."
            </div>
            <div className="testimonial-author">
              <strong>Mr. Sharma, Parent</strong>
            </div>
          </div>
        </div>
      </section>

      <section className="cta">
        <h2>Ready to Discover Your Path?</h2>
        <p>Join thousands of students who have found their ideal career path with VidyaPath AI</p>
        {isAuthenticated ? (
          <Link href="/dashboard" className="btn btn-primary">Start Recomendation</Link>
        ) : (
          <Link href="/register" className="btn-primary">Get Started</Link>
        )}
      </section>
    </div>
  )
}


export default Home
