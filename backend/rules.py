def get_laundry_rules(fabric: str, thickness: str) -> dict:
    """
    Deterministic mapping from Fabric + Thickness -> Wash Instructions.
    """
    fabric = fabric.lower()
    thickness = thickness.lower()
    
    # Defaults
    rules = {
        "wash_temperature": "Warm",
        "spin": "Normal",
        "detergent": "Regular"
    }
    
    # Specific overrides
    if fabric in ['cotton', 'canvas', 'denim', 'twill', 'gingham', 'flannel']:
        if thickness == 'thick':
            rules = {"wash_temperature": "Warm", "spin": "High", "detergent": "Strong"}
        else: # medium/thin
            rules = {"wash_temperature": "Warm", "spin": "Normal", "detergent": "Regular"}
            
    elif fabric in ['silk', 'chiffon', 'organza', 'satin', 'taffeta']:
        rules = {"wash_temperature": "Cold", "spin": "Low", "detergent": "Delicate"}
        
    elif fabric in ['wool', 'tweed', 'knit', 'fleece', 'plush', 'chenille']:
        rules = {"wash_temperature": "Cold", "spin": "Low", "detergent": "Wool Safe"}
        
    elif fabric in ['polyester', 'nylon', 'vinyl', 'jersey', 'neoprene']:
        rules = {"wash_temperature": "Warm", "spin": "Normal", "detergent": "Regular"}
        
    elif fabric in ['linen', 'crepe', 'lawn']:
        rules = {"wash_temperature": "Cool", "spin": "Low", "detergent": "Mild"}
        
    elif fabric in ['lace', 'tulle', 'velvet', 'faux_fur', 'faux_leather']:
        rules = {"wash_temperature": "Cold", "spin": "No Spin", "detergent": "Delicate"}

    return rules
