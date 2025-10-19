import axios, { AxiosInstance } from 'axios';

export class OPNsenseClient {
  private client: AxiosInstance;

  constructor(apiKey: string, apiSecret: string, baseURL: string) {
    this.client = axios.create({
      baseURL,
      auth: {
        username: apiKey,
        password: apiSecret,
      },
    });
  }

  private async get<T>(endpoint: string): Promise<T> {
    const response = await this.client.get<T>(endpoint);
    return response.data;
  }

  private async post<T>(endpoint: string, data?: any): Promise<T> {
    const response = await this.client.post<T>(endpoint, data);
    return response.data;
  }

  public getInterfaceStatistics() {
    return this.get('api/interfaces/overview/getInterfaceStatistics');
  }

  public getWireguardStatus() {
    return this.get('api/wireguard/service/getStatus');
  }

  public getAlias(aliasName: string) {
    return this.get(`api/firewall/alias/get/${aliasName}`);
  }

  public addAliasItem(aliasName: string, item: string) {
    return this.post(`api/firewall/alias/addItem/${aliasName}`, { address: item });
  }

  public async updateAlias(aliasName: string, content: string) {
    const aliasData = await this.getAlias(aliasName) as { content: string };
    aliasData.content = content;
    return this.post(`api/firewall/alias/update/${aliasName}`, aliasData);
  }

  public applyAliasChanges() {
    return this.post('api/firewall/filter/reconfigure');
  }
}
