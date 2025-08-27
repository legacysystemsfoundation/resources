
import mysql.connector, argparse
RISK_NAMES=('epoch','unixtime','timestamp','ts','seconds','sec')
ap=argparse.ArgumentParser()
ap.add_argument('--host', default='127.0.0.1'); ap.add_argument('--user')
ap.add_argument('--password'); ap.add_argument('--database')
args=ap.parse_args()
cn=mysql.connector.connect(host=args.host,user=args.user,password=args.password,database=args.database)
cur=cn.cursor(dictionary=True)
cur.execute("""
SELECT TABLE_SCHEMA, TABLE_NAME, COLUMN_NAME, DATA_TYPE, COLUMN_TYPE, IS_NULLABLE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE DATA_TYPE IN ('int','integer','mediumint','smallint','tinyint')
""")
for r in cur:
    name=r['COLUMN_NAME'].lower()
    if any(name.endswith(s) or s in name for s in RISK_NAMES):
        tbl=f"`{r['TABLE_SCHEMA']}`.`{r['TABLE_NAME']}`"; col=f"`{r['COLUMN_NAME']}`"
        null='NULL' if r['IS_NULLABLE']=='YES' else 'NOT NULL'
        print(f"-- {tbl}.{col} {r['COLUMN_TYPE']} -> BIGINT")
        print(f"ALTER TABLE {tbl} MODIFY {col} BIGINT {null} COMMENT 'epoch seconds (64-bit)';\n")
