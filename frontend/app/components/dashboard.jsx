import React from "react";
import backgroundimage from "../images/Gemini_Generated_Image_1hagbf1hagbf1hag.png";
import Link from "next/link";

function dashboard() {
  return (
    <>
      <section
        className="hero"
        style={{
          backgroundImage: `url(${backgroundimage.src})`,
          width: "100%",
          backgroundSize: "cover",
          backgroundPosition: "center",
        }}
      >
        <div className="hero-content">
          <h1>Chart Your Academic Future with Confidence</h1>

          <div>
            <p>
              <b>#. </b>VidyaPath AI is an AI-powered career guidance platform
              that helps students make informed decisions about their academic
              and career paths.
            </p>
            <p>
              <b>#. </b>Whether you're a class 10 student choosing your stream
              or a JEE aspirant predicting college admissions, VidyaPath AI
              provides personalized insights and recommendations to guide you
              towards success.
            </p>
          </div>

          <div className="hero-actions">
            <>
              <Link href="/register" className="btn-primary">
                Get Started
              </Link>
              <Link href="/login" className="btn-secondary">
                Login
              </Link>
            </>
          </div>
        </div>
      </section>

      <section className="features">
        <h2>How VidyaPath AI Helps You</h2>
        <div>
          <div className="feature mb-5 ">
            <div className="feature-card ">
              <div className="feature-icon">📊</div>
              <h3>Academic Analysis</h3>
              <p>
                Analyze your subject-wise performance to identify strengths and
                weaknesses.
              </p>
            </div>
            <div className="feature-card ">
              <div className="feature-icon">🧠</div>
              <h3>Psychometric Assessment</h3>
              <p>
                Discover your aptitudes, interests, and personality traits
                through scientific assessments.
              </p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🎯</div>
              <h3>Personalized Recommendations</h3>
              <p>
                Get AI-powered recommendations for streams, courses, and careers
                that match your profile.
              </p>
            </div>
          </div>

          <div className="feature mb-5">
            <div className="feature-card">
              <div className="feature-icon">🔮</div>
              <h3>College Admission Prediction</h3>
              <p>
                Predict your chances of admission to top colleges based on your
                JEE Mains and Advanced ranks.
              </p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">📈</div>
              <h3>Data-Driven Insights</h3>
              <p>
                Receive insights into which colleges and branches you are most
                likely to get admission in.
              </p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🎓</div>
              <h3>Personalized College Recommendations</h3>
              <p>
                Get AI-powered recommendations for colleges and courses that
                align with your predicted success rates.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="for-students ">
        <h2>For Students</h2>

        <div className="student-benefits mb-5 ">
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
              <li>
                Predict admission chances to IITs, NITs, and other colleges
                based on JEE ranks
              </li>
              <li>
                Compare colleges and branches with your predicted success rates
              </li>
              <li>
                Get personalized recommendations for college and course
                selection
              </li>
            </ul>
          </div>
        </div>

        <div className="student-benefits mb-5">
          <div className="benefit">
            <h3>JEE Aspirants</h3>
            <ul>
              <li>
                Predict your chances of admission to top engineering colleges
                based on your JEE Mains and Advanced ranks
              </li>
              <li>
                Compare colleges and branches with your predicted success rates
              </li>
              <li>
                Get personalized recommendations for college and course
                selection
              </li>
            </ul>
          </div>
        </div>
      </section>

      <section className="testimonials ">
        <h2>What Students Say</h2>

        <div className="testimonial-cards mb-5">
          <div className="testimonial-card">
            <div className="testimonial-text">
              "VidyaPath AI helped me choose the Science stream with confidence.
              The recommendations were spot on!"
            </div>
            <div className="testimonial-author">
              <strong>Rahul</strong>
            </div>
          </div>
          <div className="testimonial-card">
            <div className="testimonial-text">
              "I was confused between Engineering and Medicine. The AI analysis
              showed me which path suited me better."
            </div>
            <div className="testimonial-author">
              <strong>Priya</strong>
            </div>
          </div>
          <div className="testimonial-card">
            <div className="testimonial-text">
              "As a parent, I found the platform extremely helpful in
              understanding my child's potential and guiding them."
            </div>
            <div className="testimonial-author">
              <strong>Mr. Sharma, Parent</strong>
            </div>
          </div>
        </div>

        <div className="testimonial-cards mb-5">
          <div className="testimonial-card">
            <div className="testimonial-text">
              "VidyaPath AI's college prediction was eerily accurate! It helped
              me set realistic expectations and choose the right colleges to
              apply to."
            </div>
            <div className="testimonial-author">
              <strong>Amit</strong>
            </div>
          </div>
          <div className="testimonial-card">
            <div className="testimonial-text">
              "I was unsure about which colleges to apply to. The AI
              recommendations gave me clarity and confidence in my choices."
            </div>
            <div className="testimonial-author">
              <strong>Neha</strong>
            </div>
          </div>
          <div className="testimonial-card">
            <div className="testimonial-text">
              "The insights provided by VidyaPath AI helped me understand my
              chances of admission and plan my applications strategically."
            </div>
            <div className="testimonial-author">
              <strong>Mr. Verma, Parent</strong>
            </div>
          </div>
        </div>
      </section>

      <section className="cta">
        <h2>Ready to Discover Your Path?</h2>
        <p>
          Join thousands of students who have found their ideal career path with
          VidyaPath AI
        </p>

        <Link href="/RecomendationDashboard" className="btn btn-primary m-3">
          Start Recomendation
        </Link>

        <Link href="/register" className="btn-primary m-3">
          Get Started
        </Link>
      </section>
    </>
  );
}

export default dashboard;
