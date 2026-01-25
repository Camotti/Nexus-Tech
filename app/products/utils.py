def clean_product_data(name: str, category: str):

    """ Normaliza el texto: Quita espacios extra y ajusta mayúsculas/minúsculas.      
    """
    clean_name=  name.strip().title()
    clean_category= category.strip().upper()
    return clean_name, clean_category

