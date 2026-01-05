import React, { useEffect, useState } from 'react';
import { getRecommendations, getPopularProducts } from '../api';
import { useCart } from '../context/CartContext';
import { Link } from 'react-router-dom';
import './Recommendations.css';

interface Product {
    id: string;
    name: string;
    description: string;
    price: string;
    image: string | null;
    category: string | null;
}

const Recommendations: React.FC = () => {
    const [recommended, setRecommended] = useState<Product[]>([]);
    const [popular, setPopular] = useState<Product[]>([]);
    const [loading, setLoading] = useState(true);
    const { addToCart } = useCart();
    const [addedId, setAddedId] = useState<string | null>(null);
    const isLoggedIn = Boolean(localStorage.getItem('token'));

    useEffect(() => {
        const fetchRecs = async () => {
            try {
                const token = localStorage.getItem('token');
                if (token) {
                    const recResponse = await getRecommendations(token);
                    setRecommended(recResponse.data.recommendations);
                }

                const popResponse = await getPopularProducts();
                setPopular(popResponse.data.popular_products);
            } catch (err) {
                console.error('Error fetching recommendations:', err);
            } finally {
                setLoading(false);
            }
        };

        fetchRecs();
    }, []);

    const handleBuy = (e: React.MouseEvent, product: Product) => {
        e.preventDefault();
        const cartProduct = { ...product, image: product.image ?? '' };
        addToCart(cartProduct);
        setAddedId(product.id);
        setTimeout(() => setAddedId(null), 1000);
    };

    if (loading) return null;

    return (
        <div className="recommendations-section">
            {isLoggedIn && recommended.length > 0 && (
                <div className="rec-group">
                    <h2 className="section-title">
                        <i className="fas fa-magic"></i> Recommended for You
                    </h2>
                    <div className="rec-scroll">
                        {recommended.map(product => (
                            <div key={product.id} className="rec-card">
                                <Link to={`/products/${product.id}`} className="rec-link">
                                    <div className="rec-image-container">
                                        <img src={product.image || ''} alt={product.name} className="rec-image" />
                                        <span className="rec-tag">For You</span>
                                    </div>
                                    <div className="rec-info">
                                        <h3 className="rec-name">{product.name}</h3>
                                        <p className="rec-price">${product.price}</p>
                                    </div>
                                </Link>
                                <button
                                    className={`rec-buy-btn ${addedId === product.id ? 'added' : ''}`}
                                    onClick={(e) => handleBuy(e, product)}
                                >
                                    {addedId === product.id ? <i className="fas fa-check"></i> : <i className="fas fa-plus"></i>}
                                </button>
                            </div>
                        ))}
                    </div>
                </div>
            )}

            {popular.length > 0 && (
                <div className="rec-group">
                    <h2 className="section-title">
                        <i className="fas fa-fire"></i> Trending Now
                    </h2>
                    <div className="rec-scroll">
                        {popular.map(product => (
                            <div key={product.id} className="rec-card">
                                <Link to={`/products/${product.id}`} className="rec-link">
                                    <div className="rec-image-container">
                                        <img src={product.image || ''} alt={product.name} className="rec-image" />
                                        <span className="rec-tag popular">Popular</span>
                                    </div>
                                    <div className="rec-info">
                                        <h3 className="rec-name">{product.name}</h3>
                                        <p className="rec-price">${product.price}</p>
                                    </div>
                                </Link>
                                <button
                                    className={`rec-buy-btn ${addedId === product.id ? 'added' : ''}`}
                                    onClick={(e) => handleBuy(e, product)}
                                >
                                    {addedId === product.id ? <i className="fas fa-check"></i> : <i className="fas fa-plus"></i>}
                                </button>
                            </div>
                        ))}
                    </div>
                </div>
            )}
        </div>
    );
};

export default Recommendations;
