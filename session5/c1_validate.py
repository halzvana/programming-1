#challenge_1_validate.py
import re
from menu import MENU

code_check = re.compile(r"[ETFW][1-9]")


def is_well_formed(code: str) -> bool: 
    """Checks if the code is well formed, returns True, if else returns False."""
    
    cleaned = code.upper().strip()
    if code_check.fullmatch(cleaned):
        return True
    else:
        return False
    


def is_on_menu(code: str) -> bool: 
    """If the code is well formed and on the menu, returns True, if else returns False."""
    cleaned = code.strip().upper()                          
    if code_check.fullmatch(cleaned) and cleaned in MENU:
        return True                
    else:
        return False


def partition_codes(codes: list[str]) -> tuple[list[str], list[str], list[str]]: 
    """Checks the codes and returns a tuple of three lists: on menu, malformed, and off_menu."""
    on_menu = []
    malformed = []
    off_menu = []
    for code in codes:
        if is_on_menu(code):
            on_menu.append(code)
        elif not is_well_formed(code):
            malformed.append(code)  
        else: 
            off_menu.append(code)
    
    return on_menu, malformed, off_menu


if __name__ == "__main__":
    print(is_well_formed(" e1 "))   
    print(is_well_formed("E10"))    
    print(is_on_menu("E9"))         
    print(partition_codes(['E1', 'e1', 'E9', 'XX', 'F3', '', 'F1']))

