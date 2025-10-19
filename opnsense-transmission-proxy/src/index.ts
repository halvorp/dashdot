import express, { Request, Response } from 'express';
import { json } from 'body-parser';
import * as fs from 'fs';
import * as path from 'path';

import { OPNsenseClient } from './opnsenseClient';
import { TransmissionRPCWrapper } from './transmissionClient';
import { searchTorrents } from './torrentSearch';

// --- Configuration Loading ---
function loadConfig() {
  const configPath = path.join(__dirname, '..', 'config.json');
  try {
    const rawConfig = fs.readFileSync(configPath, 'utf-8');
    return JSON.parse(rawConfig);
  } catch (error) {
    console.error("Error loading or parsing config.json:", error);
    process.exit(1);
  }
}

const config = loadConfig();

// --- Client Initialization ---
const opnsenseClient = new OPNsenseClient(
  config.opnsense.apiKey,
  config.opnsense.apiSecret,
  config.opnsense.baseURL
);

const transmissionClient = new TransmissionRPCWrapper(config.transmission);

// --- Express App Setup ---
const app = express();
const port = process.env.PORT || 3000;

app.use(json());

// --- API Routes ---

// Health Check
app.get('/api/health', (req: Request, res: Response) => {
  res.json({ status: 'ok' });
});

// OPNsense Routes
app.get('/api/opnsense/interfaces', async (req: Request, res: Response) => {
  try {
    const stats = await opnsenseClient.getInterfaceStatistics();
    res.json(stats);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch OPNsense interface statistics.' });
  }
});

app.get('/api/opnsense/wireguard', async (req: Request, res: Response) => {
    try {
        const status = await opnsenseClient.getWireguardStatus();
        res.json(status);
    } catch (error) {
        res.status(500).json({ error: 'Failed to fetch WireGuard status.' });
    }
});

app.post('/api/opnsense/aliases/:aliasName/update', async (req: Request, res: Response) => {
    const { aliasName } = req.params;
    const { content } = req.body;
    if (!content) {
        return res.status(400).json({ error: 'Content is required.' });
    }
    try {
        await opnsenseClient.updateAlias(aliasName, content);
        const result = await opnsenseClient.applyAliasChanges();
        res.json(result);
    } catch (error) {
        res.status(500).json({ error: 'Failed to update alias and apply changes.' });
    }
});

// Transmission Routes
app.get('/api/torrents', async (req: Request, res: Response) => {
  try {
    const torrents = await transmissionClient.getTorrents();
    res.json(torrents);
  } catch (error) {
    res.status(500).json({ error: 'Failed to fetch torrents.' });
  }
});

app.post('/api/torrents/add', async (req: Request, res: Response) => {
  const { magnetLink } = req.body;
  if (!magnetLink) {
    return res.status(400).json({ error: 'magnetLink is required.' });
  }
  try {
    const result = await transmissionClient.addTorrent(magnetLink);
    res.json(result);
  } catch (error) {
    res.status(500).json({ error: 'Failed to add torrent.' });
  }
});

// Torrent Search Route
app.get('/api/torrent/search', async (req: Request, res: Response) => {
  const { query } = req.query;
  if (!query) {
    return res.status(400).json({ error: 'query is required.' });
  }
  try {
    const results = await searchTorrents(query as string);
    res.json(results);
  } catch (error) {
    res.status(500).json({ error: 'Failed to search for torrents.' });
  }
});


// --- Server Start ---
app.listen(port, () => {
  console.log(`Server is running on http://localhost:${port}`);
});
