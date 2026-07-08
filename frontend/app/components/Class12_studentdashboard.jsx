import React from "react";
import Link from "next/link";
import backgroundimage from "../images/Gemini_Generated_Image_1hagbf1hagbf1hag.png";

function Class12_student({ careerResult }) {
  const getStreamName = (stream) => {
    switch (stream) {
      case "PCM":
        return "Science (PCM)";
      case "PCB":
        return "Science (PCB)";
      case "COMMERCE":
        return "Commerce";
      case "ARTS":
        return "Arts";
      default:
        return stream;
    }
  };

  return (
    <>
      <div>
        <section
          className="career-result-banner"
          style={{
            background: "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            padding: "2rem",
            color: "white",
            marginBottom: "2rem",
          }}
        >
          <div
            className="result-content"
            style={{
              margin: "0 auto",
              display: "flex",
              flexWrap: "wrap",
              alignItems: "center",
              justifyContent: "space-between",
              gap: "2rem",
            }}
          >
            <div>
              <h2
                style={{
                  fontSize: "1.5rem",
                  fontWeight: "bold",
                  marginBottom: "0.5rem",
                }}
              >
                🎯 Your Career Assessment Result
              </h2>
              <p style={{ fontSize: "1.1rem", opacity: 0.9 }}>
                Recommended Stream:{" "}
                <strong>
                  {getStreamName(careerResult.recommended_stream)}
                </strong>
                <span
                  style={{
                    marginLeft: "1rem",
                    background: "rgba(255,255,255,0.2)",
                    padding: "0.25rem 0.75rem",
                    borderRadius: "1rem",
                  }}
                >
                  {careerResult.confidence_percentage}% Match
                </span>
              </p>
            </div>

            <div className="flex gap-3 flex-wrap">
              <div className="flex flex-col gap-1 min-w-[150px]">
                <span style={{ fontSize: "0.875rem", opacity: 0.8 }}>
                  All Streams:
                </span>
                {Object.entries(careerResult.stream_scores).map(
                  ([stream, score]) => (
                    <div
                      key={stream}
                      style={{
                        display: "flex",
                        alignItems: "center",
                        gap: "0.5rem",
                      }}
                    >
                      <span style={{ fontSize: "0.875rem" }}>
                        {getStreamName(stream)}:
                      </span>
                      <div
                        style={{
                          flex: 1,
                          height: "8px",
                          background: "rgba(255,255,255,0.2)",
                          borderRadius: "4px",
                          overflow: "hidden",
                        }}
                      >
                        <div
                          style={{
                            width: `${(score / Math.max(...Object.values(careerResult.stream_scores))) * 100}%`,
                            height: "100%",
                            background:
                              stream === careerResult.recommended_stream
                                ? "#4ade80"
                                : "rgba(255,255,255,0.5)",
                            borderRadius: "4px",
                            transition: "width 0.3s",
                          }}
                        />
                      </div>
                    </div>
                  ),
                )}
              </div>
            </div>

            <div style={{ display: "flex", gap: "1rem" }}>
              <Link
                href="/Recomendation"
                className=" md:flex btn-primary hidden"
              >
                Take New Assessment
              </Link>
            </div>
          </div>
        </section>
      </div>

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
              <b>#. </b>VidyaPath AI uses artificial intelligence to provide
              personalized career recommendations based on your academic
              performance, interests, and skills.
            </p>
          </div>

          <div className="hero-actions">
            <div style={{ gap: "15px", display: "flex" }}>
              <Link href="/RecomendationDashboard" className="btn-primary">
                Path Recommendation
              </Link>
            </div>
          </div>
        </div>
      </section>

      <section className="features">
        <h2>How VidyaPath AI Helps You</h2>
        <div>
          <div className="feature  ">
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
            <div className="feature-card">
              <div className="feature-icon">🛣️</div>
              <h3>Pathway Planning</h3>
              <p>
                Visualize your academic journey and explore different career
                pathways.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="for-students ">
        <h2>For Students</h2>

        <div className="student-benefits ">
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
      </section>

      <section className="testimonials ">
        <h2>What Students Say</h2>

        <div className="testimonial-cards">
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
      </section>

      <section className="cta">
        <h2>Ready to Discover Your Path?</h2>
        <p>
          Join thousands of students who have found their ideal career path with
          VidyaPath AI
        </p>
        {isAuthenticated ? (
          <Link href="/RecomendationDashboard" className="btn btn-primary">
            Start Recomendation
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

export default React.memo(Class12_student);
