import * as tortuga from 'tortuga';

interface SearchResult {
  magnet: string;
  [key: string]: any;
}

export async function searchTorrents(query: string, providers: string[] = ['piratebay', 'rarbg']): Promise<string[]> {
  try {
    const results = await tortuga.search(query, {
        plugins: providers,
    }) as SearchResult[];

    return results.map(result => result.magnet).filter(Boolean); // Filter out any empty magnet links
  } catch (error) {
    console.error(`Error searching for torrents with query "${query}":`, error);
    return [];
  }
}
