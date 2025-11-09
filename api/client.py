"""
API Client para comunicación con Spring Boot API
Equivalente a lib/utils.ts en Next.js
"""

import requests
from typing import Optional, Dict, Any, List, Union
import re

# API base URL
API_URL = "http://localhost:8080"


# ==================== ANIMAL API FUNCTIONS ====================

def fetch_animals(is_wild: str = "all") -> Optional[List[Dict[str, Any]]]:
    """
    Fetch animals from API with optional filter
    
    Args:
        is_wild: Filter option ("all", "wild", "no_wild")
    
    Returns:
        List of animals or None if error
    """
    try:
        url = f"{API_URL}/animals?is_wild={is_wild}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching animals: {e}")
        return None


def fetch_animal_by_id(animal_id: int) -> Optional[Dict[str, Any]]:
    """
    Fetch a single animal by ID
    
    Args:
        animal_id: ID of the animal
    
    Returns:
        Animal data or None if not found
    """
    try:
        url = f"{API_URL}/animals/{animal_id}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching animal {animal_id}: {e}")
        return None


def create_animal(data: Dict[str, Any]) -> Union[Dict[str, Any], Dict[str, bool], None]:
    """
    Create a new animal
    
    Args:
        data: Animal data
    
    Returns:
        Created animal, error409 dict, or None
    """
    try:
        url = f"{API_URL}/animals"
        headers = {"Content-Type": "application/json"}
        response = requests.post(url, json=data, headers=headers, timeout=5)

        if response.status_code == 409:
            return {"error409": True}

        if response.ok:
            return response.json()
        else:
            # Return structured error info for UI
            try:
                body = response.json()
            except:
                body = response.text[:2000]
            
            return {
                "error": True,
                "status": response.status_code,
                "body": body
            }
    except Exception as e:
        print(f"Error creating animal: {e}")
        return None


def update_animal(data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Update an existing animal
    
    Args:
        data: Animal data with id
    
    Returns:
        Updated animal or None
    """
    try:
        animal_id = data.get("id")
        url = f"{API_URL}/animals/{animal_id}"
        headers = {"Content-Type": "application/json"}
        response = requests.put(url, json=data, headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error updating animal: {e}")
        return None


def delete_animal(animal_id: int) -> bool:
    """
    Delete an animal by ID
    
    Args:
        animal_id: ID of the animal
    
    Returns:
        True if successful, False otherwise
    """
    try:
        url = f"{API_URL}/animals/{animal_id}"
        response = requests.delete(url, timeout=5)
        response.raise_for_status()
        return True
    except Exception as e:
        print(f"Error deleting animal: {e}")
        return False


def search_animals_by_weight(min_weight: float) -> Optional[List[Dict[str, Any]]]:
    """
    Search animals by minimum weight
    
    Args:
        min_weight: Minimum weight in kilograms
    
    Returns:
        List of animals or None if error
    """
    try:
        url = f"{API_URL}/animals/search/by-weight?min_weight={min_weight}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error searching animals by weight: {e}")
        return None


def search_animals_by_name(name: str) -> Optional[List[Dict[str, Any]]]:
    """
    Search animals by name (partial match, case-insensitive)
    
    Args:
        name: Text to search in animal names
    
    Returns:
        List of animals or None if error
    """
    try:
        url = f"{API_URL}/animals/search/by-name?name={name}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error searching animals by name: {e}")
        return None


# ==================== HABITAT API FUNCTIONS ====================

def fetch_habitats(is_covered: Optional[str] = None) -> Optional[List[Dict[str, Any]]]:
    """
    Fetch habitats from API with optional filter
    
    Args:
        is_covered: Filter option (None/"all", "covered", "not_covered")
    
    Returns:
        List of habitats or None if error
    """
    try:
        url = f"{API_URL}/habitats"
        
        if is_covered and is_covered != "all":
            filter_value = "true" if is_covered == "covered" else "false"
            url += f"?is_covered={filter_value}"
        
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching habitats: {e}")
        return None


def fetch_habitat_by_id(habitat_id: int) -> Optional[Dict[str, Any]]:
    """
    Fetch a single habitat by ID
    
    Args:
        habitat_id: ID of the habitat
    
    Returns:
        Habitat data or None if not found
    """
    try:
        url = f"{API_URL}/habitats/{habitat_id}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching habitat {habitat_id}: {e}")
        return None


def create_habitat(data: Dict[str, Any]) -> Union[Dict[str, Any], Dict[str, bool], None]:
    """
    Create a new habitat
    
    Args:
        data: Habitat data
    
    Returns:
        Created habitat, error409 dict, or None
    """
    try:
        url = f"{API_URL}/habitats"
        headers = {"Content-Type": "application/json"}
        response = requests.post(url, json=data, headers=headers, timeout=5)
        
        if response.status_code == 409:
            return {"error409": True}
        
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error creating habitat: {e}")
        return None


def update_habitat(data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Update an existing habitat
    
    Args:
        data: Habitat data with id
    
    Returns:
        Updated habitat or None
    """
    try:
        habitat_id = data.get("id")
        url = f"{API_URL}/habitats/{habitat_id}"
        headers = {"Content-Type": "application/json"}
        response = requests.put(url, json=data, headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error updating habitat: {e}")
        return None


def delete_habitat(habitat_id: int) -> Union[bool, Dict[str, Any]]:
    """
    Delete a habitat by ID
    
    Args:
        habitat_id: ID of the habitat
    
    Returns:
        True if successful, error dict with error409 and message if conflict, False otherwise
    """
    try:
        url = f"{API_URL}/habitats/{habitat_id}"
        response = requests.delete(url, timeout=5)
        
        if response.status_code == 409:
            error_data = response.json()
            return {
                "error409": True,
                "message": error_data.get("message", "No se puede eliminar el habitat porque está asociado a uno o más animales.")
            }
        
        response.raise_for_status()
        return True
    except Exception as e:
        print(f"Error deleting habitat: {e}")
        return False


def fetch_habitat_with_animals(habitat_id: int) -> Optional[Dict[str, Any]]:
    """
    Fetch a single habitat with its animals (Master-Detail)
    
    Args:
        habitat_id: ID of the habitat
    
    Returns:
        Habitat data with animals array or None if not found
    """
    try:
        url = f"{API_URL}/habitats/{habitat_id}/with-animals"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching habitat {habitat_id} with animals: {e}")
        return None


def fetch_all_habitats_with_animals() -> Optional[List[Dict[str, Any]]]:
    """
    Fetch all habitats with their animals
    
    Returns:
        List of habitats with animals or None if error
    """
    try:
        url = f"{API_URL}/habitats/with-animals"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching habitats with animals: {e}")
        return None


# ==================== HEALTH CHECK ====================

def check_health() -> Dict[str, Any]:
    """
    Check API health status
    
    Returns:
        Dict with status and optional data
    """
    try:
        url = f"{API_URL}/health"
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return {
                "status": "active",
                "data": response.json()
            }
        else:
            return {"status": "inactive"}
    except Exception as e:
        print(f"Error checking health: {e}")
        return {"status": "inactive"}


# ==================== UTILITY FUNCTIONS ====================

def format_datetime_for_api(datetime_str: str) -> str:
    """
    Normalize datetime strings to 'YYYY-MM-DDTHH:mm:ss' (no fractional seconds).
    - If only minutes are provided, append ':00'.
    - If fractional seconds are present, strip them.
    """
    try:
        if 'T' not in datetime_str:
            return datetime_str
        date_part, time_part = datetime_str.split('T', 1)
        # strip fractional seconds if present
        if re.match(r'^\d{2}:\d{2}:\d{2}\.\d+$', time_part):
            time_part = time_part.split('.')[0]
        # add seconds if missing
        elif re.match(r'^\d{2}:\d{2}$', time_part):
            time_part = time_part + ':00'
        # if has seconds without fraction, keep as is
        return f"{date_part}T{time_part}"
    except Exception:
        return datetime_str


def prepare_animal_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Prepare animal data for API submission
    - Format datetime
    - Remove habitat if not selected
    
    Args:
        data: Raw animal data
    
    Returns:
        Prepared data for API
    """
    prepared = data.copy()
    
    # Format birthDateTime
    if "birthDateTime" in prepared:
        prepared["birthDateTime"] = format_datetime_for_api(prepared["birthDateTime"])
    
    # Remove habitat if id is 0 or not set
    if "habitat" in prepared:
        if isinstance(prepared["habitat"], dict):
            if prepared["habitat"].get("id", 0) == 0:
                del prepared["habitat"]
    
    return prepared


def prepare_habitat_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Prepare habitat data for API submission
    - Format datetime
    
    Args:
        data: Raw habitat data
    
    Returns:
        Prepared data for API
    """
    prepared = data.copy()
    
    # Format establishedDate
    if "establishedDate" in prepared:
        prepared["establishedDate"] = format_datetime_for_api(prepared["establishedDate"])
    
    return prepared
