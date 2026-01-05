import React, { useState, useEffect } from 'react';
import { signup } from '../api'; // Import the signup API function
import { useNavigate, Link } from 'react-router-dom';
import './SignupPage.css';

interface PasswordRequirement {
  id: string;
  text: string;
  validator: (password: string) => boolean;
}

const passwordRequirements: PasswordRequirement[] = [
  {
    id: 'length',
    text: 'At least 8 characters long',
    validator: (password) => password.length >= 8,
  },
  {
    id: 'uppercase',
    text: 'Contains uppercase letter',
    validator: (password) => /[A-Z]/.test(password),
  },
  {
    id: 'lowercase',
    text: 'Contains lowercase letter',
    validator: (password) => /[a-z]/.test(password),
  },
  {
    id: 'number',
    text: 'Contains number',
    validator: (password) => /[0-9]/.test(password),
  },
  {
    id: 'special',
    text: 'Contains special character',
    validator: (password) => /[!@#$%^&*(),.?":{}|<>]/.test(password),
  },
];

function SignupPage() {
  const [form, setForm] = useState({
    username: '',
    email: '',
    password: '',
    confirmPassword: '',
  });
  const [error, setError] = useState<string | null>(null);
  const [success, setSuccess] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [validRequirements, setValidRequirements] = useState<Record<string, boolean>>({});
  const navigate = useNavigate();

  useEffect(() => {
    // Check password requirements
    const newValidRequirements: Record<string, boolean> = {};
    passwordRequirements.forEach((req) => {
      newValidRequirements[req.id] = req.validator(form.password);
    });
    setValidRequirements(newValidRequirements);
  }, [form.password]);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSuccess(null);
    setLoading(true);

    // Validate password match
    if (form.password !== form.confirmPassword) {
      setError('Passwords do not match.');
      setLoading(false);
      return;
    }

    // Validate password requirements
    const allRequirementsMet = passwordRequirements.every(
      (req) => validRequirements[req.id]
    );
    if (!allRequirementsMet) {
      setError('Please meet all password requirements.');
      setLoading(false);
      return;
    }

    try {
      const response = await signup({
        username: form.username,
        email: form.email,
        password: form.password,
      });
      console.log('Signup successful', response.data);
      setSuccess('Account created successfully! Redirecting to login...');
      
      // Redirect to login page after 2 seconds
      setTimeout(() => {
        navigate('/login');
      }, 2000);
    } catch (err: any) {
      if (err.response && err.response.data) {
        setError(
          err.response.data.username ||
          err.response.data.email ||
          err.response.data.password ||
          'Signup failed.'
        );
      } else {
        setError('Signup failed. Please try again.');
      }
      console.error('Signup error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="signup-page">
      <div className="signup-container">
        <div className="signup-header">
          <h1>Create Account</h1>
          <p>Join us and start shopping</p>
        </div>

        {error && (
          <div className="error-message">
            <i className="fas fa-exclamation-circle"></i>
            {error}
          </div>
        )}

        {success && (
          <div className="success-message">
            <i className="fas fa-check-circle"></i>
            {success}
          </div>
        )}

        <form onSubmit={handleSubmit} className="signup-form">
          <div className="form-group">
            <label htmlFor="username">Username</label>
            <i className="fas fa-user"></i>
            <input
              type="text"
              id="username"
              name="username"
              value={form.username}
              onChange={handleChange}
              placeholder="Choose a username"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="email">Email</label>
            <i className="fas fa-envelope"></i>
            <input
              type="email"
              id="email"
              name="email"
              value={form.email}
              onChange={handleChange}
              placeholder="Enter your email"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="password">Password</label>
            <i className="fas fa-lock"></i>
            <input
              type="password"
              id="password"
              name="password"
              value={form.password}
              onChange={handleChange}
              placeholder="Create a password"
              required
            />
            <div className="password-requirements">
              <ul>
                {passwordRequirements.map((req) => (
                  <li key={req.id} className={validRequirements[req.id] ? 'valid' : ''}>
                    <i className={`fas fa-${validRequirements[req.id] ? 'check' : 'times'}`}></i>
                    {req.text}
                  </li>
                ))}
              </ul>
            </div>
          </div>

          <div className="form-group">
            <label htmlFor="confirmPassword">Confirm Password</label>
            <i className="fas fa-lock"></i>
            <input
              type="password"
              id="confirmPassword"
              name="confirmPassword"
              value={form.confirmPassword}
              onChange={handleChange}
              placeholder="Confirm your password"
              required
            />
          </div>

          <button type="submit" className="signup-button" disabled={loading}>
            {loading ? (
              <>
                <div className="loading-spinner"></div>
                Creating Account...
              </>
            ) : (
              <>
                <i className="fas fa-user-plus"></i>
                Create Account
              </>
            )}
          </button>
        </form>

        <div className="social-signup">
          <p>Or sign up with</p>
          <div className="social-buttons">
            <button className="social-button" title="Sign up with Google">
              <i className="fab fa-google"></i>
            </button>
            <button className="social-button" title="Sign up with Facebook">
              <i className="fab fa-facebook-f"></i>
            </button>
            <button className="social-button" title="Sign up with Twitter">
              <i className="fab fa-twitter"></i>
            </button>
          </div>
        </div>

        <div className="login-link">
          Already have an account? <Link to="/login">Sign in</Link>
        </div>
      </div>
    </div>
  );
}

export default SignupPage; 