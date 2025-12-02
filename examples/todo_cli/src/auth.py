"""Authentication module for Supabase ToDo app"""
from typing import Optional, Dict, Any
from supabase import Client
from shared.supabase_client import supabase


class AuthManager:
    """Manages user authentication"""
    
    def __init__(self, client: Optional[Client] = None):
        self.client = client or supabase
    
    def sign_up(self, email: str, password: str) -> Dict[str, Any]:
        """
        Sign up a new user
        
        Args:
            email: User email address
            password: User password
            
        Returns:
            Dictionary containing user data and session, or error information
        """
        try:
            response = self.client.auth.sign_up({
                "email": email,
                "password": password,
            })
            
            # Check if there's an error in the response
            if hasattr(response, 'error') and response.error:
                return {
                    "success": False,
                    "error": response.error.message if hasattr(response.error, 'message') else str(response.error),
                }
            
            return {
                "success": True,
                "user": response.user,
                "session": response.session,
            }
        except Exception as e:
            # Extract more detailed error information
            error_msg = str(e)
            if hasattr(e, 'message'):
                error_msg = e.message
            elif hasattr(e, 'args') and len(e.args) > 0:
                error_msg = str(e.args[0])
            
            return {
                "success": False,
                "error": error_msg,
            }
    
    def sign_in(self, email: str, password: str) -> Dict[str, Any]:
        """
        Sign in an existing user
        
        Args:
            email: User email address
            password: User password
            
        Returns:
            Dictionary containing user data and session, or error information
        """
        try:
            response = self.client.auth.sign_in_with_password({
                "email": email,
                "password": password,
            })
            
            # Check if there's an error in the response
            if hasattr(response, 'error') and response.error:
                return {
                    "success": False,
                    "error": response.error.message if hasattr(response.error, 'message') else str(response.error),
                }
            
            return {
                "success": True,
                "user": response.user,
                "session": response.session,
            }
        except Exception as e:
            # Extract more detailed error information
            error_msg = str(e)
            if hasattr(e, 'message'):
                error_msg = e.message
            elif hasattr(e, 'args') and len(e.args) > 0:
                error_msg = str(e.args[0])
            
            return {
                "success": False,
                "error": error_msg,
            }
    
    def sign_out(self) -> Dict[str, Any]:
        """
        Sign out the current user
        
        Returns:
            Dictionary indicating success or error
        """
        try:
            self.client.auth.sign_out()
            return {"success": True}
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
            }
    
    def get_current_user(self) -> Optional[Dict[str, Any]]:
        """
        Get the current authenticated user
        
        Returns:
            User dictionary if authenticated, None otherwise
        """
        try:
            user = self.client.auth.get_user()
            if user.user:
                return {
                    "id": user.user.id,
                    "email": user.user.email,
                }
            return None
        except Exception:
            return None
    
    def is_authenticated(self) -> bool:
        """
        Check if user is currently authenticated
        
        Returns:
            True if authenticated, False otherwise
        """
        return self.get_current_user() is not None

