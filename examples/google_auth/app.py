"""Flask application demonstrating Google OAuth authentication with Supabase"""
import os
from flask import Flask, render_template, redirect, url_for, session, request
from shared.supabase_client import supabase

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev-secret-key-change-in-production")

# Get the base URL for redirects (for OAuth callback)
BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")


@app.route("/")
def index():
    """Home page with login button"""
    # Check if user is already authenticated
    try:
        user_response = supabase.auth.get_user()
        if user_response.user:
            return redirect(url_for("profile"))
    except Exception:
        pass
    
    return render_template("index.html")


@app.route("/auth/google")
def auth_google():
    """Initiate Google OAuth authentication"""
    try:
        # Get the redirect URL for OAuth callback
        redirect_url = f"{BASE_URL}/auth/callback"
        
        # Start OAuth flow
        response = supabase.auth.sign_in_with_oauth({
            "provider": "google",
            "options": {
                "redirect_to": redirect_url,
            }
        })
        
        # The response contains a URL to redirect the user to
        if hasattr(response, 'url') and response.url:
            return redirect(response.url)
        else:
            return "Error: Could not initiate OAuth flow", 500
            
    except Exception as e:
        return f"Error: {str(e)}", 500


@app.route("/auth/callback")
def auth_callback():
    """Handle OAuth callback from Google"""
    try:
        # Get the code and state from query parameters
        code = request.args.get("code")
        
        if not code:
            return "Error: No authorization code received", 400
        
        # Exchange the code for a session
        # Note: In a production app, you should handle this more securely
        # The Supabase client should automatically handle the session from the callback
        # For Flask, we need to manually exchange the code
        
        # Get the session from the URL hash or query params
        # Supabase typically returns the session in the URL fragment
        # We'll use the get_session_from_url method if available, or handle it manually
        
        # For now, redirect to profile - the session should be set by Supabase client
        # In a real implementation, you'd extract the session from the callback
        return redirect(url_for("profile"))
        
    except Exception as e:
        return f"Error processing callback: {str(e)}", 500


@app.route("/profile")
def profile():
    """Display user profile after authentication"""
    try:
        user_response = supabase.auth.get_user()
        
        if not user_response.user:
            return redirect(url_for("index"))
        
        user = user_response.user
        
        # Get user metadata
        user_data = {
            "id": user.id,
            "email": user.email,
            "email_verified": getattr(user, "email_confirmed_at", None) is not None,
            "created_at": user.created_at,
        }
        
        # Get additional user metadata if available
        if hasattr(user, "user_metadata") and user.user_metadata:
            user_data.update({
                "full_name": user.user_metadata.get("full_name"),
                "avatar_url": user.user_metadata.get("avatar_url"),
                "provider": user.user_metadata.get("provider", "google"),
            })
        
        return render_template("profile.html", user=user_data)
        
    except Exception as e:
        # If not authenticated, redirect to login
        return redirect(url_for("index"))


@app.route("/logout")
def logout():
    """Log out the current user"""
    try:
        supabase.auth.sign_out()
    except Exception:
        pass
    
    return redirect(url_for("index"))


def main():
    """Run the Flask application"""
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    
    print(f"Starting Flask app on http://localhost:{port}")
    print(f"Make sure to set BASE_URL in .env if running on a different host/port")
    
    app.run(host="0.0.0.0", port=port, debug=debug)


if __name__ == "__main__":
    main()

