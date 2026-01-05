import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import axios from 'axios';
import { useCart } from '../context/CartContext'; // Import useCart hook

const API_URL = 'http://127.0.0.1:8000/api/';

interface Product {
  id: string;
  name: string;
  description: string;
  price: string;
  image: string | null | undefined; // Make image type compatible with CartContext
  category: string | null;
}

// Define interfaces for Comment and Rating based on backend serializers
interface Comment {
  id: string;
  product: string; // Assuming product ID
  user: string; // Assuming username string
  text: string;
  created_at: string; // Or Date if you parse it
}

interface Rating {
  id: string;
  product: string; // Assuming product ID
  user: string; // Assuming username string
  rating: number;
  created_at: string; // Or Date if you parse it
}

function ProductDetailPage() {
  const { id } = useParams<{ id: string }>(); // Specify id type
  const [product, setProduct] = useState<Product | null>(null);
  const [comments, setComments] = useState<Comment[]>([]); // Specify type
  const [ratings, setRatings] = useState<Rating[]>([]);   // Specify type
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [newCommentText, setNewCommentText] = useState('');
  const [newRating, setNewRating] = useState(0);
  const isLoggedIn = Boolean(localStorage.getItem('token'));
  const username = localStorage.getItem('username'); // Get username for rating check
  const { addToCart } = useCart(); // Use the useCart hook
  const [quantity, setQuantity] = useState(1); // Add state for quantity

  useEffect(() => {
    const fetchProductDetails = async () => {
      try {
        const productId = id; // Use string ID
        if (!productId) {
          setError('Invalid product ID.');
          setLoading(false);
          return;
        }
        // Fetch product details
        const productResponse = await axios.get<Product>(API_URL + 'products/' + productId + '/');
        setProduct(productResponse.data);

        // Fetch comments for this product
        const commentsResponse = await axios.get<Comment[]>(API_URL + 'comments/?product_id=' + productId);
        setComments(commentsResponse.data);

        // Fetch ratings for this product
        const ratingsResponse = await axios.get<Rating[]>(API_URL + 'ratings/?product_id=' + productId);
        setRatings(ratingsResponse.data);

      } catch (err) {
        setError('Failed to fetch product details, comments, or ratings.');
        console.error('Error fetching product data:', err);
      } finally {
        setLoading(false);
      }
    };

    fetchProductDetails();
  }, [id]);

  // Calculate average rating
  const averageRating = ratings.length > 0
    ? (ratings.reduce((sum, rating) => sum + rating.rating, 0) / ratings.length).toFixed(1)
    : 'No ratings yet';

  // Handle comment submission
  const handleCommentSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newCommentText.trim() || !isLoggedIn) return; // Don't submit empty comments or if not logged in

    try {
      const token = localStorage.getItem('token');
      const productId = id;
      if (!productId) {
        console.error('Invalid product ID for comment submission.');
        return;
      }
      const response = await axios.post<Comment>(
        API_URL + 'comments/',
        { product: productId, text: newCommentText },
        {
          headers: {
            'Authorization': `Token ${token}`,
          },
        }
      );
      setComments([...comments, response.data]);
      setNewCommentText('');
    } catch (err) {
      console.error('Error submitting comment:', err);
      // Optionally, show an error message to the user
    }
  };

  // Handle rating submission
  const handleRatingSubmit = async () => {
    if (newRating === 0 || !isLoggedIn) return; // Don't submit 0 rating or if not logged in

    try {
      const token = localStorage.getItem('token');
      const productId = id;
      if (!productId) {
        console.error('Invalid product ID for rating submission.');
        return;
      }
      // Find existing rating by the logged-in user
      const existingRating = ratings.find((rating) => rating.user === username);

      if (existingRating) {
        // If rating exists, update it (requires PUT or PATCH endpoint)
        await axios.put<Rating>(
          API_URL + `ratings/${existingRating.id}/`,
          { product: productId, rating: newRating },
          {
            headers: {
              'Authorization': `Token ${token}`,
            },
          }
        );
        // Update the rating in the local state
        setRatings(ratings.map((rating) =>
          rating.id === existingRating.id ? { ...rating, rating: newRating } : rating
        ));

      } else {
        // If no rating exists, create a new one
        const response = await axios.post<Rating>(
          API_URL + 'ratings/',
          { product: productId, rating: newRating },
          {
            headers: {
              'Authorization': `Token ${token}`,
            },
          }
        );
        setRatings([...ratings, response.data]); // Add new rating to the list
      }
      // You might want to refetch ratings or recalculate average more robustly here

    } catch (err) {
      console.error('Error submitting rating:', err);
      // Optionally, show an error message to the user
    }
  };

  if (loading) {
    return <div>Loading product details...</div>;
  }

  if (error) {
    return <div>Error: {error}</div>;
  }

  if (!product) {
    return <div>Product not found.</div>;
  }

  // Handle Add to Cart button click
  const handleAddToCart = () => {
    if (product && quantity > 0) {
      const productForCart = {
        id: product.id,
        name: product.name,
        price: product.price,
        image: product.image === null ? '' : product.image
      };
      addToCart(productForCart);
    }
  };

  return (
    <div className="product-detail-page container mt-4">
      <div className="row">
        <div className="col-md-6">
          <h1>{product.name}</h1>
          {product.image && <img src={product.image} alt={product.name} className="img-fluid" style={{ maxWidth: '300px' }} referrerPolicy="no-referrer" />}
          <p><strong>Price:</strong> ${product.price}</p>
          <p><strong>Category:</strong> {product.category}</p>
          <p>{product.description}</p>

          {/* Add Quantity Selector and Add to Cart button */}
          <div className="d-flex align-items-center mt-3">
            <input
              type="number"
              min="1"
              value={quantity}
              onChange={(e) => setQuantity(parseInt(e.target.value, 10))}
              style={{ width: '60px', marginRight: '10px' }}
              className="form-control"
            />
            <button onClick={handleAddToCart} className="btn btn-success">Add to Cart</button>
          </div>

        </div>
        <div className="col-md-6">
          <h2>Ratings</h2>
          <p>Average Rating: {averageRating} / 5</p>

          {isLoggedIn ? (
            <div>
              <h4>Leave a Rating</h4>
              <div>
                {[1, 2, 3, 4, 5].map((star) => (
                  <span
                    key={star}
                    style={{ cursor: 'pointer', color: star <= newRating ? 'gold' : 'gray' }}
                    onClick={() => setNewRating(star)}
                  >
                    &#9733;
                  </span>
                ))}
              </div>
              <button onClick={handleRatingSubmit} className="btn btn-sm btn-primary mt-2">Submit Rating</button>
            </div>
          ) : (
            <p>Please log in to leave a rating.</p>
          )}

          <h2 className="mt-4">Comments</h2>
          {comments.length === 0 ? (
            <p>No comments yet.</p>
          ) : (
            <ul className="list-group">
              {comments.map((comment) => (
                <li key={comment.id} className="list-group-item">
                  <strong>{comment.user}:</strong> {comment.text}
                  <small className="float-end text-muted">{new Date(comment.created_at).toLocaleDateString()}</small>
                </li>
              ))}
            </ul>
          )}

          {isLoggedIn ? (
            <div className="mt-4">
              <h4>Leave a Comment</h4>
              <form onSubmit={handleCommentSubmit}>
                <div className="mb-3">
                  <textarea
                    className="form-control"
                    rows={3}
                    placeholder="Your comment"
                    value={newCommentText}
                    onChange={(e) => setNewCommentText(e.target.value)}
                    required
                  ></textarea>
                </div>
                <button type="submit" className="btn btn-primary">Submit Comment</button>
              </form>
            </div>
          ) : (
            <p className="mt-4">Please log in to leave a comment.</p>
          )}
        </div>
      </div>
    </div>
  );
}

export default ProductDetailPage; 