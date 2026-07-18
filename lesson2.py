# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# =============================================================================
# 下载个股数据
# =============================================================================
import baostock as bs
import pandas as pd

#### 登陆系统 ####
lg = bs.login()

rs = bs.query_history_k_data_plus("sh.600000","date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctChg,isST",start_date='2026-01-01', end_date='2026-12-31',frequency="d", adjustflag="2")

#### 打印结果集 ####
data_list = []
while (rs.error_code == '0') & rs.next():
    # 获取一条记录，将记录合并在一起
    data_list.append(rs.get_row_data())
result = pd.DataFrame(data_list, columns=rs.fields)

# =============================================================================
# 下载成分股数据
# =============================================================================
import baostock as bs
import pandas as pd
   
# 登陆系统
lg = bs.login()
# 获取上证50成分股
rs = bs.query_sz50_stocks()

# 打印结果集
sz50_stocks = []
while (rs.error_code == '0') & rs.next():
   # 获取一条记录，将记录合并在一起
   sz50_stocks.append(rs.get_row_data())
上证50成分股 = pd.DataFrame(sz50_stocks, columns=rs.fields)



# =============================================================================
# 下载成分股数据
# =============================================================================
import numpy as np
临时list=np.empty([52,50])
for i in range(50):
    rs = bs.query_history_k_data_plus(上证50成分股['code'][i],"date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctChg,isST",start_date='2026-01-01', end_date='2026-12-31',frequency="d", adjustflag="2")
    
    #### 打印结果集 ####
    data_list = []
    while (rs.error_code == '0') & rs.next():
        # 获取一条记录，将记录合并在一起
        data_list.append(rs.get_row_data())
    result = pd.DataFrame(data_list, columns=rs.fields)
    个股收益率=result['pctChg']
    
    临时list[:,i]=个股收益率

import numpy as np
临时df=pd.DataFrame(临时list)
#数据保存
临时df.to_stata('D:/data.dta', write_index=False)
#数据读取
file_path = 'D:/data.dta'
成分股数据df = pd.read_stata(file_path)
