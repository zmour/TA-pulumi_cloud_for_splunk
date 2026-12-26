"""API description of this add-on, read by ta_core."""
ADDON = "TA-pulumi_cloud_for_splunk"
ROOT = "ta_pulumi_cloud_for_splunk"
STREAMS = {'pulumi_cloud_audit': {'sourcetype': 'pulumi:audit',
                        'spec': {'url': '{url}/api/orgs/{organization}/auditlogs/v2',
                                 'headers': {'Authorization': 'token {api_token}'},
                                 'records': 'auditLogEvents',
                                 'time': 'timestamp',
                                 'start': ('startTime', 'epoch'),
                                 'end': ('endTime', 'epoch'),
                                 'page': {'type': 'cursor',
                                          'path': 'continuationToken',
                                          'param': 'continuationToken'}}}}
