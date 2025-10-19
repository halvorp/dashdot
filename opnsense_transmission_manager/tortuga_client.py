from tortuga.search import search_providers

def search_torrents(query, providers=['piratebay', 'rarbg']):
    """
    Searches for torrents using the tortuga library.

    :param query: The search query.
    :param providers: A list of providers to search.
    :return: A list of magnet links.
    """
    results = search_providers(query=query, providers=providers)
    return [result['magnet_link'] for result in results]
