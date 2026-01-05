import React, { useEffect, useState } from 'react';
import { getProducts } from '../api'; // Import the API function
import { useCart } from '../context/CartContext';
import { Link } from 'react-router-dom';
import Recommendations from '../components/Recommendations';
import './ProductsPage.css';

interface Product {
  id: string;
  name: string;
  description: string;
  price: string;
  image: string | null;
  category: string | null; // Assuming category name is returned
}

function ProductsPage() {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const { addToCart } = useCart();
  const [addedId, setAddedId] = useState<string | null>(null);
  const [selectedCategory, setSelectedCategory] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState('');

  useEffect(() => {
    const fetchProducts = async () => {
      try {
        const response = await getProducts();
        setProducts(response.data);
      } catch (err) {
        setError('Failed to fetch products.');
        console.error('Error fetching products:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchProducts();
  }, []);

  const handleBuy = (e: React.MouseEvent, product: Product) => {
    e.preventDefault(); // Prevent navigation when clicking the buy button
    const cartProduct = { ...product, image: product.image ?? '' };
    addToCart(cartProduct);
    setAddedId(product.id);
    setTimeout(() => setAddedId(null), 1000);
  };

  // Get unique categories
  const categories = Array.from(new Set(products.map(product => product.category).filter(Boolean)));

  // Filter products based on category and search query
  const filteredProducts = products.filter(product => {
    const matchesCategory = !selectedCategory || product.category === selectedCategory;
    const matchesSearch = product.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
      product.description.toLowerCase().includes(searchQuery.toLowerCase());
    return matchesCategory && matchesSearch;
  });

  if (loading) {
    return (
      <div className="loading-container">
        <div className="loading-spinner"></div>
        <p>Loading products...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="error-container">
        <i className="fas fa-exclamation-circle"></i>
        <p>{error}</p>
      </div>
    );
  }

  return (
    <div className="products-page">
      <Recommendations />
      <div className="products-header">
        <h1>Our Products</h1>
        <div className="search-bar">
          <i className="fas fa-search"></i>
          <input
            type="text"
            placeholder="Search products..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
          />
        </div>
      </div>

      <div className="products-filters">
        <button
          className={`filter-btn ${!selectedCategory ? 'active' : ''}`}
          onClick={() => setSelectedCategory(null)}
        >
          All Products
        </button>
        {categories.map(category => (
          <button
            key={category}
            className={`filter-btn ${selectedCategory === category ? 'active' : ''}`}
            onClick={() => setSelectedCategory(category)}
          >
            {category}
          </button>
        ))}
      </div>

      <div className="product-grid">
        {filteredProducts.map(product => (
          <div key={product.id} className="product-card">
            <Link to={`/products/${product.id}`} className="product-link">
              <div className="product-image-container">
                {product.image ? (
                  <img src={product.image} alt={product.name} className="product-image" referrerPolicy="no-referrer" />
                ) : (
                  <div className="no-image">
                    <i className="fas fa-box"></i>
                  </div>
                )}
                {product.category && (
                  <span className="product-category">{product.category}</span>
                )}
              </div>
              <div className="product-info">
                <h2 className="product-name">{product.name}</h2>
                <p className="product-description">{product.description}</p>
                <div className="product-price">${product.price}</div>
              </div>
            </Link>
            <button
              className={`buy-button ${addedId === product.id ? 'added' : ''}`}
              onClick={(e) => handleBuy(e, product)}
            >
              {addedId === product.id ? (
                <>
                  <i className="fas fa-check"></i> Added
                </>
              ) : (
                <>
                  <i className="fas fa-shopping-cart"></i> Add to Cart
                </>
              )}
            </button>
          </div>
        ))}
      </div>

      {filteredProducts.length === 0 && (
        <div className="no-products">
          <i className="fas fa-search"></i>
          <p>No products found matching your criteria.</p>
        </div>
      )}
    </div>
  );
}

export default ProductsPage;