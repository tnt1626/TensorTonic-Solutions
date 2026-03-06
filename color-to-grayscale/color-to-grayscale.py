def color_to_grayscale(image):
    """
    Convert an RGB image to grayscale using luminance weights.
    """
    if not image:
        return []
        
    h = len(image)
    w = len(image[0])
    gray_scale = [[0.0] * w for _ in range(h)]
    
    for i in range(h):
        for j in range(w):
            pixel = image[i][j]
            gray_scale[i][j] = 0.299 * pixel[0] + 0.587 * pixel[1] + 0.114 * pixel[2]

    return gray_scale
    