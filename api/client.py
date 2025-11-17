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


# ==================== KEEPER API FUNCTIONS ====================

def fetch_keepers(is_active: Optional[bool] = None) -> Optional[List[Dict[str, Any]]]:
    """
    Fetch keepers from API with optional filter
    
    Args:
        is_active: Filter by active status (None for all, True for active, False for inactive)
    
    Returns:
        List of keepers or None if error
    """
    try:
        url = f"{API_URL}/keepers"
        
        if is_active is not None:
            url += f"?is_active={'true' if is_active else 'false'}"
        
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching keepers: {e}")
        return None


def fetch_keeper_by_id(keeper_id: int) -> Optional[Dict[str, Any]]:
    """
    Fetch a single keeper by ID
    
    Args:
        keeper_id: ID of the keeper
    
    Returns:
        Keeper data or None if not found
    """
    try:
        url = f"{API_URL}/keepers/{keeper_id}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching keeper {keeper_id}: {e}")
        return None


def create_keeper(data: Dict[str, Any]) -> Union[Dict[str, Any], Dict[str, bool], None]:
    """
    Create a new keeper
    
    Args:
        data: Keeper data
    
    Returns:
        Created keeper, error409 dict, or None
    """
    try:
        url = f"{API_URL}/keepers"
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
        print(f"Error creating keeper: {e}")
        return None


def update_keeper(data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """
    Update an existing keeper
    
    Args:
        data: Keeper data with id
    
    Returns:
        Updated keeper or None
    """
    try:
        keeper_id = data.get("id")
        url = f"{API_URL}/keepers/{keeper_id}"
        headers = {"Content-Type": "application/json"}
        response = requests.put(url, json=data, headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error updating keeper: {e}")
        return None


def delete_keeper(keeper_id: int) -> bool:
    """
    Delete a keeper by ID
    
    Args:
        keeper_id: ID of the keeper
    
    Returns:
        True if successful, False otherwise
    """
    try:
        url = f"{API_URL}/keepers/{keeper_id}"
        response = requests.delete(url, timeout=5)
        response.raise_for_status()
        return True
    except Exception as e:
        print(f"Error deleting keeper: {e}")
        return False


def search_keepers_by_specialization(specialization: str) -> Optional[List[Dict[str, Any]]]:
    """
    Search keepers by specialization
    
    Args:
        specialization: Exact specialization to search
    
    Returns:
        List of keepers or None if error
    """
    try:
        url = f"{API_URL}/keepers/search/by-specialization?specialization={specialization}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error searching keepers by specialization: {e}")
        return None


def search_keepers_by_experience(min_years: int) -> Optional[List[Dict[str, Any]]]:
    """
    Search keepers by minimum years of experience
    
    Args:
        min_years: Minimum years of experience
    
    Returns:
        List of keepers ordered by experience desc, or None if error
    """
    try:
        url = f"{API_URL}/keepers/search/by-experience?min_years={min_years}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error searching keepers by experience: {e}")
        return None


def search_keepers_by_name(name: str) -> Optional[List[Dict[str, Any]]]:
    """
    Search keepers by name (partial match in first or last name)
    
    Args:
        name: Text to search in keeper names
    
    Returns:
        List of keepers or None if error
    """
    try:
        url = f"{API_URL}/keepers/search/by-name?name={name}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error searching keepers by name: {e}")
        return None


def search_active_keepers_by_specialization(specialization: str) -> Optional[List[Dict[str, Any]]]:
    """
    Search active keepers by specialization
    
    Args:
        specialization: Specialization to search
    
    Returns:
        List of active keepers or None if error
    """
    try:
        url = f"{API_URL}/keepers/search/active-by-specialization?specialization={specialization}"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error searching active keepers by specialization: {e}")
        return None


# ==================== ANIMAL-KEEPER ASSIGNMENT FUNCTIONS ====================

def assign_keeper_to_animal(animal_id: int, keeper_id: int) -> Optional[Dict[str, Any]]:
    """
    Assign a keeper to an animal
    
    Args:
        animal_id: ID of the animal
        keeper_id: ID of the keeper to assign
    
    Returns:
        Updated animal data or None if error
    """
    try:
        url = f"{API_URL}/animals/{animal_id}/assign-keeper"
        headers = {"Content-Type": "application/json"}
        data = {"keeperId": keeper_id}
        response = requests.put(url, json=data, headers=headers, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error assigning keeper to animal: {e}")
        return None


def fetch_animal_with_keeper(animal_id: int) -> Optional[Dict[str, Any]]:
    """
    Fetch an animal with its keeper information
    
    Args:
        animal_id: ID of the animal
    
    Returns:
        Dict with 'animal' and 'keeper' keys, or None if error
    """
    try:
        url = f"{API_URL}/animals/{animal_id}/with-keeper"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching animal with keeper: {e}")
        return None


def fetch_all_animals_with_keepers() -> Optional[List[Dict[str, Any]]]:
    """
    Fetch all animals with their keeper information
    
    Returns:
        List of dicts with 'animal' and 'keeper' keys, or None if error
    """
    try:
        url = f"{API_URL}/animals/with-keepers"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching animals with keepers: {e}")
        return None


def prepare_keeper_data(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Prepare keeper data for API submission
    
    Args:
        data: Raw keeper data
    
    Returns:
        Prepared data for API
    """
    prepared = data.copy()
    
    # Ensure proper data types
    if "yearsOfExperience" in prepared:
        prepared["yearsOfExperience"] = int(prepared["yearsOfExperience"])
    
    if "isActive" in prepared:
        prepared["isActive"] = bool(prepared["isActive"])
    
    return prepared
