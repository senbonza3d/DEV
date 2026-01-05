import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import './Navbar.css';

function Navbar() {
  const navigate = useNavigate();
  const isLoggedIn = Boolean(localStorage.getItem('token'));

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('is_superuser');
    localStorage.removeItem('username');
    navigate('/');
  };

  return (
    <nav className="navbar">
      <div className="navbar-container">
        <Link to="/" className="navbar-logo">
          SwiftBox
        </Link>
        <div className="navbar-links">
          <Link to="/products" className="navbar-link">Products</Link>
          {localStorage.getItem('is_superuser') === 'true' && (
            <Link to="/dashboard" className="navbar-link">Dashboard</Link>
          )}
          <Link to="/cart" className="navbar-link">Basket</Link>
          {!isLoggedIn ? (
            <>
              <Link to="/login" className="navbar-link">Login</Link>
              <Link to="/signup" className="navbar-link">Sign Up</Link>
            </>
          ) : (
            <>
              <Link to="/orders" className="navbar-link">My Orders</Link>
              <button className="navbar-link navbar-logout" onClick={handleLogout}>
                Logout
              </button>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}

export default Navbar;