def calculate_scale(ref_pixel_width, known_width_cm):
    """Return pixels per cm scale factor."""
    return ref_pixel_width / known_width_cm

def measure_object(obj_pixel_width, pixels_per_cm):
    """Convert object width in pixels to real-world cm."""
    return obj_pixel_width / pixels_per_cm
