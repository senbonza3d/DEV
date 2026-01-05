import React from 'react';
import { Link } from 'react-router-dom';
import './HeroSection.css';

function HeroSection() {
  return (
    <div className="hero-section">
      <div className="hero-overlay"></div>
      <div className="hero-content">
        <div className="hero-text">
          <h1 className="animate-text">Welcome to SwiftBox</h1>
          <p className="animate-text-delay">We deliver anything, anywhere in the world—fast, safe, and reliable!</p>
          <div className="hero-features">
            <div className="feature">
              <i className="fas fa-truck"></i>
              <span>Fast Delivery</span>
            </div>
            <div className="feature">
              <i className="fas fa-shield-alt"></i>
              <span>Safe & Secure</span>
            </div>
            <div className="feature">
              <i className="fas fa-globe"></i>
              <span>Worldwide</span>
            </div>
          </div>
          <Link to="/products" className="shop-now-btn">
            <span>SHOP NOW</span>
            <i className="fas fa-arrow-right"></i>
          </Link>
        </div>
      </div>
    </div>
  );
}

export default HeroSection; 