import React, { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Chart as ChartJS, ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement, Title } from 'chart.js';
import { Doughnut, Bar } from 'react-chartjs-2';
import axios from 'axios';

ChartJS.register(ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement, Title);

const API_URL = 'http://127.0.0.1:8000/api/';

interface OrderItem {
  id: string;
  product: { name: string }; // Assuming product name is nested
  quantity: number;
  price: string; // Price at the time of order
}

interface Order {
  id: string;
  user: { username: string }; // Assuming username is nested
  created_at: string;
  total_price: string;
  delivery_address: string;
  is_delivered: boolean;
  items: OrderItem[]; // Nested order items
}

function DashboardPage() {
  const navigate = useNavigate();
  const [users, setUsers] = useState([]);
  const [products, setProducts] = useState([]);
  const [orders, setOrders] = useState<Order[]>([]); // Add state for orders
  const [loadingOrders, setLoadingOrders] = useState(true); // Loading state for orders
  const [ordersError, setOrdersError] = useState<string | null>(null); // Error state for orders

  const handleLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('is_superuser');
    localStorage.removeItem('username');
    navigate('/');
  };

  useEffect(() => {
    // Fetch users (if you have a users endpoint)
    axios.get(API_URL + 'users/').then(res => setUsers(res.data)).catch(() => { });
    // Fetch products
    axios.get(API_URL + 'products/').then(res => setProducts(res.data)).catch(() => { });
  }, []);

  useEffect(() => {
    const fetchOrders = async () => {
      try {
        const token = localStorage.getItem('token');
        if (!token) {
          setOrdersError('Authentication token not found.');
          setLoadingOrders(false);
          return;
        }
        const response = await axios.get<Order[]>(API_URL + 'admin/orders/', {
          headers: {
            'Authorization': `Token ${token}`,
          },
        });
        setOrders(response.data);
      } catch (err) {
        setOrdersError('Failed to fetch orders.');
        console.error('Error fetching orders:', err);
      } finally {
        setLoadingOrders(false);
      }
    };
    // Only fetch orders if the user is logged in (and assumed to be admin for this page)
    if (localStorage.getItem('token')) {
      fetchOrders();
    }
  }, []); // Fetch orders when the component mounts

  // Sample data for charts (can update with real data later)
  const doughnutData = {
    labels: ['Chrome', 'IE', 'Firefox', 'Safari', 'Opera'],
    datasets: [
      {
        data: [30, 10, 20, 25, 15],
        backgroundColor: ['#007bff', '#28a745', '#ffc107', '#dc3545', '#17a2b8'],
      },
    ],
  };

  const barData = {
    labels: ['January', 'February', 'March', 'April', 'May', 'June', 'July'],
    datasets: [
      {
        label: 'Products',
        backgroundColor: '#007bff',
        data: [12, 19, 3, 5, 2, 3, 7],
      },
      {
        label: 'Users',
        backgroundColor: '#ffc107',
        data: [2, 3, 20, 5, 1, 4, 9],
      },
    ],
  };

  return (
    <div className="container-fluid mt-4">
      <div className="d-flex justify-content-between align-items-center mb-4">
        <h2>Dashboard</h2>
        <button className="btn btn-danger" onClick={handleLogout}>
          <i className="fas fa-sign-out-alt"></i> Logout
        </button>
      </div>
      <div className="row mb-4">
        <div className="col-md-3">
          <div className="card text-white bg-primary mb-3">
            <div className="card-body">
              <h5 className="card-title">New Orders</h5>
              <h2>{orders.length}</h2> {/* Display actual order count */}
              <p className="card-text">More info</p>
            </div>
          </div>
        </div>
        <div className="col-md-3">
          <div className="card text-white bg-success mb-3">
            <div className="card-body">
              <h5 className="card-title">Bounce Rate</h5>
              <h2>53%</h2>
              <p className="card-text">More info</p>
            </div>
          </div>
        </div>
        <div className="col-md-3">
          <div className="card text-white bg-warning mb-3">
            <div className="card-body">
              <h5 className="card-title">User Registrations</h5>
              <h2>{users.length}</h2>
              <p className="card-text">More info</p>
            </div>
          </div>
        </div>
        <div className="col-md-3">
          <div className="card text-white bg-danger mb-3">
            <div className="card-body">
              <h5 className="card-title">Unique Visitors</h5>
              <h2>65</h2>
              <p className="card-text">More info</p>
            </div>
          </div>
        </div>
      </div>
      <div className="row mb-4">
        <div className="col-md-6">
          <div className="card mb-3">
            <div className="card-header">Doughnut Chart</div>
            <div className="card-body">
              <Doughnut data={doughnutData} />
            </div>
          </div>
        </div>
        <div className="col-md-6">
          <div className="card mb-3">
            <div className="card-header">Bar Chart</div>
            <div className="card-body">
              <Bar data={barData} />
            </div>
          </div>
        </div>
      </div>
      <div className="row mb-4">
        {/* Order List Section */}
        <div className="col-md-12">
          <div className="card mb-3">
            <div className="card-header">Recent Orders</div>
            <div className="card-body p-0">
              {loadingOrders ? (
                <p>Loading orders...</p>
              ) : ordersError ? (
                <p>Error loading orders: {ordersError}</p>
              ) : orders.length === 0 ? (
                <p>No orders placed yet.</p>
              ) : (
                <table className="table mb-0 table-striped">
                  <thead>
                    <tr>
                      <th>Order ID</th>
                      <th>User</th>
                      <th>Date</th>
                      <th>Total</th>
                      <th>Delivery Address</th>
                      <th>Status</th>
                      <th>Items</th>
                    </tr>
                  </thead>
                  <tbody>
                    {orders.map(order => (
                      <tr key={order.id}>
                        <td>{order.id}</td>
                        <td>{order.user.username}</td>
                        <td>{new Date(order.created_at).toLocaleDateString()}</td>
                        <td>${parseFloat(order.total_price).toFixed(2)}</td>
                        <td>{order.delivery_address}</td>
                        <td>{order.is_delivered ? 'Delivered' : 'Pending'}</td>
                        <td>
                          <ul className="list-unstyled">
                            {order.items.map(item => (
                              <li key={item.id}>{item.product.name} x{item.quantity} (${item.price})</li>
                            ))}
                          </ul>
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              )}
            </div>
          </div>
        </div>
        {/* Keep Products Table and Quick Form if desired, or remove */}
        <div className="col-md-8">
          <div className="card mb-3">
            <div className="card-header">Products Table</div>
            <div className="card-body p-0">
              <table className="table mb-0">
                <thead>
                  <tr>
                    <th>#</th>
                    <th>Name</th>
                    <th>Price</th>
                    <th>Category</th>
                  </tr>
                </thead>
                <tbody>
                  {products.slice(0, 5).map((product: any, idx: number) => (
                    <tr key={product.id}>
                      <td>{idx + 1}</td>
                      <td>{product.name}</td>
                      <td>{product.price}</td>
                      <td>{product.category}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
        <div className="col-md-4">
          <div className="card mb-3">
            <div className="card-header">Quick Form</div>
            <div className="card-body">
              <form>
                <div className="mb-3">
                  <label className="form-label">Assignee's email</label>
                  <input type="email" className="form-control" placeholder="example.com" />
                </div>
                <div className="mb-3">
                  <label className="form-label">Ticket title</label>
                  <input type="text" className="form-control" placeholder="Ticket title" />
                </div>
                <button type="submit" className="btn btn-primary">Submit</button>
              </form>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default DashboardPage;