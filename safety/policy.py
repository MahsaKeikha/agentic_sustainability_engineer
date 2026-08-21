def authorize(action,human_approved=False):
 c={"publish_claim","certify_metric","commit_target","approve_offset"}
 return human_approved if action in c else True