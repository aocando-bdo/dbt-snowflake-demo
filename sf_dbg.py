import traceback
import snowflake.connector
from snowflake.connector.errors import DatabaseError
creds = dict(user='AOCANDO', password='IbF=6j+ABW#I5z]2V,&:', role='ACCOUNTADMIN', database='analytics', warehouse='transforming', schema='dbt_aocando', protocol='https', port=443, host='SO71992-BDO-DBT-PROJECTS.snowflakecomputing.com', client_session_keep_alive=False, insecure_mode=False)
try:
    ctx = snowflake.connector.connect(**creds)
    print('connected', ctx.is_connected())
    ctx.close()
except Exception as e:
    print('type', type(e))
    print('repr', repr(e))
    print('str', str(e))
    if hasattr(e, '__dict__'):
        print('dict', e.__dict__)
    traceback.print_exc()