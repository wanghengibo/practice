# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 09:12:12 2026

@author: hengs
"""

import baostock as bs
import pandas as pd

#### 登陆系统 ####
lg = bs.login()

rs = bs.query_history_k_data_plus("sh.600000","date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctChg,isST,peTTM,pbMRQ,psTTM,pcfNcfTTM,isST",start_date='2026-01-01', end_date='2026-12-31',frequency="d", adjustflag="2")
bs_data=rs.data

方法1
#### 打印结果集 ####
data_list = []
while (rs.error_code == '0') & rs.next():
    # 获取一条记录，将记录合并在一起
    data_list.append(rs.get_row_data())
result = pd.DataFrame(data_list, columns=rs.fields)

方法2
import numpy as np
result2=np.empty(47,18).astype(str)
for i in range(47):
    result2[1,:]=bs_data[1]
result_df=pd.DataFrame(result2,columns=date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctChg,isST,peTTM,pbMRQ,psTTM,pcfNcfTTM,isST)




#### 结果集输出到csv文件 ####   
result.to_csv("D:\\history_A_stock_k_data.csv", index=False)
print(result)

#### 登出系统 ####
bs.logout()