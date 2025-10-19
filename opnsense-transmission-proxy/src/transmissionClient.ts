import { TransmissionClient, Torrent } from '@brielov/transmission-rpc';

interface TransmissionConfig {
  host: string;
  port: number;
  username?: string;
  password?: string;
}

export class TransmissionRPCWrapper {
  private client: TransmissionClient;

  constructor(config: TransmissionConfig) {
    this.client = new TransmissionClient({
      url: new URL(`http://${config.host}:${config.port}/transmission/rpc`),
      username: config.username,
      password: config.password,
    });
  }

  public getTorrents(fields: (keyof Torrent)[] = ['id', 'name', 'rateDownload', 'status']): Promise<Torrent[]> {
    return this.client.getTorrents({ fields });
  }

  public addTorrent(magnetLink: string) {
    return this.client.addTorrent({ filename: magnetLink });
  }

  public startTorrents(ids: number | number[]) {
    return this.client.startTorrents({ ids });
  }

  public stopTorrents(ids: number | number[]) {
    return this.client.stopTorrents({ ids });
  }

  public removeTorrents(ids: number | number[], deleteLocalData = false) {
    return this.client.removeTorrents({ ids, 'delete-local-data': deleteLocalData });
  }
}
