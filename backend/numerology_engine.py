import re
from datetime import datetime
from typing import Dict, List
import numpy as np

class AdvancedNumerologyCalculator:
    """Advanced numerology calculations with numpy"""
    
    @staticmethod
    def calculate_life_path(birth_date: str) -> Dict:
        """Calculate life path number with detailed analysis"""
        try:
            # Clean and validate date
            clean_date = re.sub(r'[^\d]', '', birth_date)
            if len(clean_date) not in [6, 8]:
                return {"error": "Please provide date in MM/DD/YYYY or MMDDYYYY format"}
            
            # Convert to numpy array for calculation
            digits = np.array([int(d) for d in clean_date])
            total = np.sum(digits)
            
            calculation_steps = [f"Sum of {''.join(clean_date)} = {total}"]
            
            # Reduce to single digit or master number
            current = total
            while current > 9 and current not in [11, 22, 33]:
                new_total = sum(int(d) for d in str(current))
                calculation_steps.append(f"Reduce {current} to {new_total}")
                current = new_total
            
            is_master = current in [11, 22, 33]
            
            return {
                "success": True,
                "life_path_number": current,
                "is_master_number": is_master,
                "calculation_steps": calculation_steps,
                "birth_date": birth_date,
                "calculated_at": datetime.now().isoformat()
            }
            
        except Exception as e:
            return {"error": f"Invalid date format: {str(e)}"}
    
    @staticmethod
    def calculate_personal_year(birth_date: str, target_year: int = None) -> Dict:
        """Calculate personal year number"""
        if target_year is None:
            target_year = datetime.now().year
        
        life_path_result = AdvancedNumerologyCalculator.calculate_life_path(birth_date)
        
        if "life_path_number" in life_path_result:
            life_path = life_path_result["life_path_number"]
            personal_year = (life_path + target_year) % 9
            personal_year = 9 if personal_year == 0 else personal_year
            
            # Personal year meanings
            meanings = {
                1: "New beginnings and fresh starts",
                2: "Partnerships and cooperation", 
                3: "Creativity and self-expression",
                4: "Hard work and stability",
                5: "Change and freedom",
                6: "Family and responsibility",
                7: "Spiritual growth and introspection",
                8: "Success and abundance",
                9: "Completion and endings"
            }
            
            return {
                "success": True,
                "personal_year": personal_year,
                "life_path_number": life_path,
                "target_year": target_year,
                "meaning": meanings.get(personal_year, "A year of growth"),
                "description": f"Year of {meanings.get(personal_year, 'personal growth')}"
            }
        
        return {"error": "Could not calculate personal year"}
