"""IP Allowlist with CIDR Rules. Allow/deny CIDR rules where the longest matching prefix wins."""
import ipaddress
class IpPolicy:
    def __init__(self,default_allow=False):
        self.rules=[]; self.default_allow=default_allow
    def add(self,cidr,allow=True):
        self.rules.append((ipaddress.ip_network(cidr,strict=False),allow)); return self
    def is_allowed(self,ip):
        address=ipaddress.ip_address(ip); best=None; decision=self.default_allow
        for network,allow in self.rules:
            if address.version!=network.version: continue
            if address in network and (best is None or network.prefixlen>best):
                best=network.prefixlen; decision=allow
        return decision
