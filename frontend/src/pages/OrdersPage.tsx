import React, { useEffect, useState } from 'react';
import axios from 'axios';
import './OrdersPage.css';

const API_URL = 'http://127.0.0.1:8000/api/';

interface OrderItem {
    id: string;
    product: {
        name: string;
        image: string;
        price: string;
    };
    quantity: number;
    price: string;
}

interface Order {
    id: string;
    created_at: string;
    total_price: string;
    is_delivered: boolean;
    items: OrderItem[];
    delivery_address: string;
    city: string;
    state: string;
    zip_code: string;
}

const OrdersPage: React.FC = () => {
    const [orders, setOrders] = useState<Order[]>([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState<string | null>(null);

    useEffect(() => {
        const fetchOrders = async () => {
            try {
                const token = localStorage.getItem('token');
                if (!token) {
                    setError('Please login to view your orders.');
                    setLoading(false);
                    return;
                }

                const response = await axios.get(`${API_URL}admin/orders/`, {
                    headers: {
                        'Authorization': `Token ${token}`,
                    },
                });
                setOrders(response.data);
            } catch (err) {
                setError('Failed to fetch orders. Please try again later.');
                console.error('Error fetching orders:', err);
            } finally {
                setLoading(false);
            }
        };

        fetchOrders();
    }, []);

    if (loading) {
        return (
            <div className="orders-page loading">
                <div className="loader"></div>
                <p>Loading your orders...</p>
            </div>
        );
    }

    return (
        <div className="orders-page">
            <div className="orders-container">
                <h1>My Orders</h1>
                {error && <div className="error-message">{error}</div>}

                {orders.length === 0 ? (
                    <div className="no-orders">
                        <i className="fas fa-box-open"></i>
                        <p>You haven't placed any orders yet.</p>
                    </div>
                ) : (
                    <div className="orders-list">
                        {orders.map((order) => (
                            <div key={order.id} className="order-card">
                                <div className="order-header">
                                    <div className="order-info">
                                        <span className="order-id">Order #{order.id.slice(-6).toUpperCase()}</span>
                                        <span className="order-date">{new Date(order.created_at).toLocaleDateString()}</span>
                                    </div>
                                    <div className={`order-status ${order.is_delivered ? 'delivered' : 'pending'}`}>
                                        {order.is_delivered ? 'Delivered' : 'Processing'}
                                    </div>
                                </div>

                                <div className="order-items">
                                    {order.items.map((item) => (
                                        <div key={item.id} className="order-item">
                                            <img src={item.product.image} alt={item.product.name} className="item-image" />
                                            <div className="item-details">
                                                <span className="item-name">{item.product.name}</span>
                                                <span className="item-quantity">Qty: {item.quantity}</span>
                                            </div>
                                            <span className="item-price">${parseFloat(item.price).toFixed(2)}</span>
                                        </div>
                                    ))}
                                </div>

                                <div className="order-footer">
                                    <div className="order-address">
                                        <strong>Shipping to:</strong>
                                        <p>{order.delivery_address}, {order.city}, {order.state} {order.zip_code}</p>
                                    </div>
                                    <div className="order-total">
                                        <span>Total Amount</span>
                                        <span className="total-price">${parseFloat(order.total_price).toFixed(2)}</span>
                                    </div>
                                </div>
                            </div>
                        ))}
                    </div>
                )}
            </div>
        </div>
    );
};

export default OrdersPage;
