def summarize_proposal_safe(text: str) -> dict:
    """
    Extract structured signals from a chunk.
    """
    
    signals = {
        "assignment": False,
        "intercreditor": False,
        "events_of_default": False,
        "notices": False,
        "security": False,
        "covenants": False,
        "definitions": False,
        "senior": False,  # ✅ ADDED THIS
        "agent": False    # ✅ ADDED THIS
    }
    
    lower = text.lower()
    
    # Smart detection
    signals["assignment"] = any(word in lower for word in ["assignment", "transfer", "novation"])
    signals["intercreditor"] = "intercreditor" in lower
    signals["events_of_default"] = any(phrase in lower for phrase in ["event of default", "default", "covenant breach"])
    signals["notices"] = any(word in lower for word in ["notice", "address", "communication"])
    signals["security"] = any(phrase in lower for phrase in ["security agent", "transaction security", "collateral", "charge"])
    signals["covenants"] = any(word in lower for word in ["covenant", "undertaking", "representation"])
    signals["definitions"] = any(word in lower for word in ["definition", "interpretation", "meaning"])
    signals["senior"] = "senior" in lower and "facility" in lower  # ✅ FIXED
    signals["agent"] = any(word in lower for word in ["agent", "facility agent", "security agent"])
    
    return signals