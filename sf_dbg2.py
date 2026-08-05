import snowflake.connector
from snowflake.connector.errors import DatabaseError
creds = dict(user='AOCANDO', password='IbF=6j+ABW#I5z]2V,&:', role='ACCOUNTADMIN', database='analytics', warehouse='transforming', schema='dbt_aocando', protocol='https', port=443, client_session_keep_alive=False, insecure_mode=False)
for account, host in [
    ('SO71992-BDO_DBT_PROJECTS', 'SO71992-BDO-DBT-PROJECTS.snowflakecomputing.com'),
    ('SO71992-BDO-DBT-PROJECTS', 'SO71992-BDO-DBT-PROJECTS.snowflakecomputing.com'),
]:
    print('ACCOUNT=', account, 'HOST=', host)
    kwargs = creds.copy()
    kwargs['account'] = account
    kwargs['host'] = host
    try:
        ctx = snowflake.connector.connect(**kwargs)
        print('connected', ctx.is_connected())
        ctx.close()
    except DatabaseError as e:
        print(type(e).__name__, e)
    except Exception as e:
        print(type(e).__name__, e)