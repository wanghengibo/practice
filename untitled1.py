# -*- coding: utf-8 -*-
"""
Created on Thu Mar 26 09:13:08 2026

@author: hengs
"""

# -*- coding: utf-8 -*-
"""
Created on Thu Mar 26 08:23:24 2026

@author: hengs
"""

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


import numpy as np
临时list=np.empty([len(result['date']),len(上证50成分股)])
for i in range(50):
    rs = bs.query_history_k_data_plus(上证50成分股['code'][0],"date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctChg,isST,peTTM,pbMRQ,psTTM,pcfNcfTTM,isST",start_date='2026-01-01', end_date='2026-12-31',frequency="d", adjustflag="2")
    bs_data=rs.data
    
    #方法1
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
临时df.to_stata(':/data.dta', write_index=False)
#数据读取
file_path = 'E:/data.dta'
成分股数据df = pd.read_stata(file_path)
成分股数据df.index=result['date']
成分股数据df.columns=上证50成分股['code_name']



