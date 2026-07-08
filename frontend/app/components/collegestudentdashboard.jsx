import React from "react";
import Link from "next/link";
import backgroundimage from "../images/Gemini_Generated_Image_1hagbf1hagbf1hag.png";
import { useAuth } from "../context/AuthContext";

function collegestudentdashboard() {
  const { isAuthenticated } = useAuth();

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
              {" "}
              <b>#. </b>Predict Your College Admission Chances with VidyaPath AI
            </p>
          </div>

          <div className="hero-actions">
            <div style={{ gap: "15px", display: "flex" }}>
              <Link href="/dashboard" className="btn-primary">
                College Prediction
              </Link>
            </div>
          </div>
        </div>
      </section>

      <section className="features">
        <h2>How VidyaPath AI Helps You</h2>
        <div>
          <div className="feature">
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
            <div className="feature-card">
              <div className="feature-icon">🛣️</div>
              <h3>Career Pathway Planning</h3>
              <p>
                Visualize your potential academic and career pathways based on
                your predicted college admissions.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="for-students ">
        <h2>For Students</h2>

        <div className="student-benefits">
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

        <div className="testimonial-cards">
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
        <h2>Ready to Predict Your College Admission Chances?</h2>
        <p>
          Join thousands of students who have made informed college choices with
          VidyaPath AI
        </p>
        {isAuthenticated ? (
          <Link href="/dashboard" className="btn btn-primary">
            Start Prediction
          </Link>
        ) : (
          <Link href="/register" className="btn-primary">
            Get Started
          </Link>
        )}
      </section>
    </>
  );
}

export default collegestudentdashboard;
