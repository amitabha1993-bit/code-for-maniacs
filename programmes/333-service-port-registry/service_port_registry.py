"""Service Port Registry. Detect port conflicts across services and suggest the next free port."""
RESERVED={22:"ssh",80:"http",443:"https",5432:"postgres",6379:"redis",3306:"mysql"}
def find_conflicts(services):
    seen={}; conflicts=[]
    for service in services:
        key=(service["port"],service.get("protocol","tcp").lower(),service.get("env","prod"))
        if key in seen:
            conflicts.append({"port":key[0],"protocol":key[1],"env":key[2],
                              "services":[seen[key],service["name"]]})
        else: seen[key]=service["name"]
        if service["port"]<1024 and not service.get("allow_privileged"):
            conflicts.append({"port":service["port"],"protocol":key[1],"env":key[2],
                              "services":[service["name"]],"warning":"privileged port"})
    return conflicts
def suggest_port(services,start=8000,protocol="tcp",env="prod"):
    used={s["port"] for s in services if s.get("protocol","tcp")==protocol and s.get("env","prod")==env}
    port=start
    while port in used or port in RESERVED: port+=1
    return port
