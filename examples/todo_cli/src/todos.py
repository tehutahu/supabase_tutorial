"""ToDo management module"""
from typing import Optional, List, Dict, Any
from supabase import Client
from shared.supabase_client import supabase
from .auth import AuthManager


class TodoManager:
    """Manages ToDo operations"""
    
    def __init__(self, client: Optional[Client] = None):
        self.client = client or supabase
        self.auth = AuthManager(client)
    
    def create(self, title: str, description: Optional[str] = None) -> Dict[str, Any]:
        """
        Create a new ToDo
        
        Args:
            title: ToDo title
            description: Optional ToDo description
            
        Returns:
            Dictionary containing created ToDo or error information
        """
        if not self.auth.is_authenticated():
            return {
                "success": False,
                "error": "User must be authenticated to create todos",
            }
        
        user = self.auth.get_current_user()
        if not user:
            return {
                "success": False,
                "error": "Could not get current user",
            }
        
        try:
            todo_data = {
                "user_id": user["id"],
                "title": title,
                "completed": False,
            }
            if description:
                todo_data["description"] = description
            
            response = self.client.table("todos").insert(todo_data).execute()
            
            if response.data and len(response.data) > 0:
                return {
                    "success": True,
                    "todo": response.data[0],
                }
            return {
                "success": False,
                "error": "Failed to create todo",
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
            }
    
    def list_all(self) -> Dict[str, Any]:
        """
        List all ToDos for the current user
        
        Returns:
            Dictionary containing list of ToDos or error information
        """
        if not self.auth.is_authenticated():
            return {
                "success": False,
                "error": "User must be authenticated to list todos",
            }
        
        user = self.auth.get_current_user()
        if not user:
            return {
                "success": False,
                "error": "Could not get current user",
            }
        
        try:
            response = (
                self.client.table("todos")
                .select("*")
                .eq("user_id", user["id"])
                .order("created_at", desc=True)
                .execute()
            )
            
            return {
                "success": True,
                "todos": response.data or [],
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
            }
    
    def update(
        self,
        todo_id: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        completed: Optional[bool] = None,
    ) -> Dict[str, Any]:
        """
        Update a ToDo
        
        Args:
            todo_id: ID of the ToDo to update
            title: Optional new title
            description: Optional new description
            completed: Optional completion status
            
        Returns:
            Dictionary containing updated ToDo or error information
        """
        if not self.auth.is_authenticated():
            return {
                "success": False,
                "error": "User must be authenticated to update todos",
            }
        
        user = self.auth.get_current_user()
        if not user:
            return {
                "success": False,
                "error": "Could not get current user",
            }
        
        update_data = {}
        if title is not None:
            update_data["title"] = title
        if description is not None:
            update_data["description"] = description
        if completed is not None:
            update_data["completed"] = completed
        
        if not update_data:
            return {
                "success": False,
                "error": "No fields to update",
            }
        
        try:
            response = (
                self.client.table("todos")
                .update(update_data)
                .eq("id", todo_id)
                .eq("user_id", user["id"])
                .execute()
            )
            
            if response.data and len(response.data) > 0:
                return {
                    "success": True,
                    "todo": response.data[0],
                }
            return {
                "success": False,
                "error": "Todo not found or update failed",
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
            }
    
    def toggle_complete(self, todo_id: str) -> Dict[str, Any]:
        """
        Toggle the completion status of a ToDo
        
        Args:
            todo_id: ID of the ToDo to toggle
            
        Returns:
            Dictionary containing updated ToDo or error information
        """
        # First get the current state
        list_result = self.list_all()
        if not list_result["success"]:
            return list_result
        
        todo = next((t for t in list_result["todos"] if t["id"] == todo_id), None)
        if not todo:
            return {
                "success": False,
                "error": "Todo not found",
            }
        
        return self.update(todo_id, completed=not todo["completed"])
    
    def delete(self, todo_id: str) -> Dict[str, Any]:
        """
        Delete a ToDo
        
        Args:
            todo_id: ID of the ToDo to delete
            
        Returns:
            Dictionary indicating success or error
        """
        if not self.auth.is_authenticated():
            return {
                "success": False,
                "error": "User must be authenticated to delete todos",
            }
        
        user = self.auth.get_current_user()
        if not user:
            return {
                "success": False,
                "error": "Could not get current user",
            }
        
        try:
            response = (
                self.client.table("todos")
                .delete()
                .eq("id", todo_id)
                .eq("user_id", user["id"])
                .execute()
            )
            
            return {
                "success": True,
                "message": "Todo deleted successfully",
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
            }

