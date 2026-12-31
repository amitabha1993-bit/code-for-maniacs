"""Incident Severity Classifier. Classify incidents SEV1-SEV4 from impact, users, duration and data/security flags."""
def classify(users_affected=0,total_users=0,duration_minutes=0,data_loss=False,
             security=False,core_service_down=False,degraded_only=False):
    reasons=[]; score=0
    share=(users_affected/total_users) if total_users else 0
    if security: score+=50; reasons.append("security incident")
    if data_loss: score+=50; reasons.append("data loss")
    if core_service_down: score+=40; reasons.append("core service down")
    if share>=0.5: score+=40; reasons.append("majority of users affected")
    elif share>=0.1: score+=25; reasons.append("many users affected")
    elif users_affected>0: score+=10; reasons.append("some users affected")
    if duration_minutes>=240: score+=20; reasons.append("long duration")
    elif duration_minutes>=60: score+=10; reasons.append("over an hour")
    if degraded_only and not core_service_down: score=max(0,score-15); reasons.append("degraded only")
    if score>=70: severity,response="SEV1",15
    elif score>=45: severity,response="SEV2",60
    elif score>=20: severity,response="SEV3",240
    else: severity,response="SEV4",1440
    return {"severity":severity,"score":score,"reasons":reasons,
            "response_target_minutes":response,"page_oncall":severity in ("SEV1","SEV2")}
