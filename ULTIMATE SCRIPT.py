# -*- coding: utf-8 -*-
"""
Created on Tue Nov 18 12:22:34 2025

@author: Sable F Murphy
"""


"""
Created on Tue Apr  8 22:56:18 2025

@author: Sable F Murphy
"""
import pomegranate as pom
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, ListedColormap
import seaborn as sns

os.chdir('C:/Users/Sable F Murphy/OneDrive - University of New Orleans/Foster-Martinez Lab/CSAP/')

df = pd.read_csv('C:/Users/Sable F Murphy/OneDrive - University of New Orleans/Foster-Martinez Lab/CSAP/SOM_veg_class_CRMS_siteLevel_2006_2024.csv')

vegdat = df
site_dict = dict(tuple(vegdat.groupby('Site')))
bmu_dict = dict(tuple(vegdat.groupby('BMU')))
year_dict = dict(tuple(vegdat.groupby('Year')))

years = vegdat['Year'].unique()
years

sites = sorted(vegdat['Site'].unique())
sites

bmus = sorted(vegdat['BMU'].unique())
len(bmus)

vcts = vegdat['Community Type'].unique()
vcts

bmu_change = {}
bmu_change

c = pd.DataFrame()
gg = pd.DataFrame(columns = bmus)

site_vct = pd.DataFrame()
vct_lookup_dict = {1:'Maidencane', 2:'Three-Square', 3:'Rosseau Cane', 4:'Paspalum',
              5:'Wiregrass', 6:'Bulltongue', 7:'Needlerush', 8:'Bulrush',
              9:'Brackish Mix', 10:'Oystergrass', 11:'Saltgrass'}
vct_names_list = ['Maidencane', 'Three-Square', 'Rosseau Cane', 'Paspalum', 
                  'Wiregrass', 'Bulltongue', 'Needlerush', 'Bulrush', 'Brackish Mix',
                  'Oystergrass', 'Saltgrass']
for year in year_dict.keys():
    counts = year_dict.get(year)
    counts = counts['Community Type'].value_counts()
    print(counts)

vct_nums = list(range(1,12))
vct_nums = [str(x) for x in vct_nums]
xcolor = sns.color_palette("bright", len(vct_nums))

vct_palette = dict(zip(vct_nums, xcolor))
vct_palette
def starting_years(dic, sites):
    start_years = []
    for i in sites:
        df = dic.get(i)
        year = df.iloc[0,0]
        start_years.append(year)
    start_years = set(start_years)
    return start_years
    

def lookup_gen(df, col1, col2):
    unique1 = sorted(col1.unique())
    
    unique2 = []
    for val in sorted(col1.unique()):
        index = np.where(df[col1.name] == val)
        val2 = vegdat['Community Type'].loc[index[0]]
        unique2val = val2.unique()
        
        unique2 = np.append(unique2, unique2val)
    
    new_df = pd.DataFrame({col1.name:unique1, col2.name:unique2})
    return new_df

lookup_table = lookup_gen(vegdat, vegdat['BMU'], vegdat['Community Type'])

def get_initial_conds(site_dict):
        
    starting_vcts = []
    starting_years = []
    for site in site_dict:
        df = site_dict.get(site)
        start_year = df['Year'].iloc[0]
        starting_years = np.append(starting_years, start_year)
        
        start_vct = df['Community Type'].iloc[0]
        starting_vcts = np.append(starting_vcts, start_vct)
    new_df = pd.DataFrame()
    new_df['Site'] = site_dict.keys()
    new_df['Starting Year'] = starting_years
    new_df['Starting VCT'] = starting_vcts
    return new_df

initial_conds = get_initial_conds(site_dict)

hist_start_vcts_series = initial_conds['Starting VCT'].value_counts()
st_vct_sorted = hist_start_vcts_series.sort_index(ascending = True)
st_vct_sorted

hist_start_vcts_series.index
hist_start_vcts = pd.DataFrame({'VCT':hist_start_vcts_series.index,
                               'Total Observations':hist_start_vcts_series.values})

hist_start_vcts = hist_start_vcts.sort_values(by='VCT')

start_years = starting_years(site_dict, sites)


def counts(vegdat, designation, palette, time):
    if time == 'all':
        if designation == 'VCT':
            size = 12
        if designation == 'BMU':
            size = 261
        if designation == 'VCT':
            index = pd.Series(sorted(vegdat['Community Type'].value_counts().index))
            index
            counts = pd.Series(vegdat['Community Type']).value_counts()
            counts = counts.sort_index(ascending = True)
            counts_df = counts
            
            year = sorted(vegdat['Year'].unique())
            palette = sns.color_palette("pastel", size)
            ploty = sns.barplot(x = counts.index, y = counts, palette = vct_palette)
            fig, (ax1,ax2) = plt.subplots(2, 1, sharex=True, figsize=(10,6))
            fig.subplots_adjust(hspace=0.05)
            sns.barplot(x = counts.index, y = counts, ax = ax1, palette = vct_palette)
            sns.barplot(x = counts.index, y = counts, ax = ax2, palette = vct_palette)
            ax1.set_ylim(1500,2100)
            ax2.set_ylim(0,800)
            ax1.set_title(f'Total Observed Instances of VCTs\n{year}')
            ax2.set_xlabel('VCTs')
            ax2.set_ylabel('Count')
            ax2.set_xticklabels(vct_names_list)
            ax2.tick_params(rotation = 85)
            ax1.set_ylabel('')
            ax1.spines.bottom.set_visible(False)
            ax2.spines.top.set_visible(False)
            ax1.xaxis.tick_top()
            ax2.tick_params(labeltop=False)
            d = .5  
            kwargs = dict(marker=[(-1, -d), (1, d)], markersize=12,
                          linestyle="none", color='k', mec='k', mew=1, clip_on=False)
            ax1.plot([0, 1], [0, 0], transform=ax1.transAxes, **kwargs)
            ax2.plot([0, 1], [1, 1], transform=ax2.transAxes, **kwargs)
            plt.savefig('VCT Counts ALL YEARS.png', dpi = 600)
            plt.show()
        if designation == 'BMU':
            index = pd.Series(sorted(vegdat['BMU'].value_counts().index))
            counts = pd.Series(vegdat['BMU']).value_counts()
            counts = counts.sort_index(ascending = True)
            counts_df = counts
            year = sorted(vegdat['Year'].unique())
            palette = sns.color_palette("pastel", size)
            fig, (ax1,ax2) = plt.subplots(2, 1, sharex=True, figsize=(10,6))
            fig.subplots_adjust(hspace=0.05)
            sns.barplot(x = counts.index, y = counts, ax = ax1, palette = 'pastel')
            sns.barplot(x = counts.index, y = counts, ax = ax2, palette = 'pastel')
            ax1.set_ylim(300,600)
            ax2.set_ylim(0,150)
            ax2.set_title('')
            ax1.set_title(f'Total Observed Instances of BMUs\n{year}')
            ax1.set_xlabel('BMUs')
            ax1.set_ylabel('Count')
            plt.savefig('BMU Counts ALL YEARS.png', dpi = 600)
            plt.show()
    if time == 'yearly':
        if designation == 'VCT':
            size = 12
        if designation == 'BMU':
            size = 261
        if designation == 'VCT':
            counts_df = pd.DataFrame()
            for year in year_dict.keys():
                index = pd.Series(sorted(vegdat['Community Type'].value_counts().index))
                counts = year_dict.get(year)
                counts = counts['Community Type'].value_counts()
                palette = sns.color_palette("pastel", size)
                ploty = sns.barplot(x = counts.index, y = counts, palette = vct_palette)
                ploty.set_title(f'Total Observed Instances of VCTs\n{year}')
                ploty.set_xlabel('VCTs')
                ploty.set_ylabel('Count')
                ploty.set_ylim(0, 130)
                ploty.set_xticklabels(labels = vct_names_list)
                ploty.tick_params(rotation = 85)
                plt.savefig(f'VCT Counts for year {year}', dpi = 600)
                plt.show()
                counts_df = pd.concat([counts_df,counts])
        if designation == 'BMU':
            counts_df = pd.DataFrame()   
            for year in year_dict.keys():
                index = pd.Series(sorted(vegdat['BMU'].value_counts().index))
                counts = year_dict.get(year)
                counts = counts['BMU'].value_counts()
                palette = sns.color_palette("pastel", size)
                ploty = sns.barplot(x = counts.index, y = counts, palette = palette)
                ploty.set_title(f'Total Observed Instances of BMUs\n{year}')
                ploty.set_xlabel('BMUs')
                ploty.set_ylabel('Count')
                ploty.set_ylim(0, 50)
                plt.savefig(f'BMU Counts year {year}', dpi = 600)
                plt.show()
                counts_df = pd.concat([counts_df,counts])
    return counts_df

vct_counts = counts(vegdat, 'VCT', 'pastel', 'all')
bmu_counts = counts(vegdat, 'BMU', 'pastel', 'all')
vct_counts_yearly = counts(vegdat, 'VCT', 'pastel', 'yearly')
bmu_counts_yearly = counts(vegdat, 'BMU', 'pastel', 'yearly')

def counts_minus_starting(vegdat, designation, palette):
    if designation == 'VCT':
        size = 12
    if designation == 'BMU':
        size = 261
    if designation == 'VCT':
        index = pd.Series(sorted(vegdat['Community Type'].value_counts().index))
        index
        counts = pd.Series(vegdat['Community Type']).value_counts()
        counts = counts.sort_index(ascending = True)
        counts = counts - st_vct_sorted
        counts
        
           
        # Set the palette
        
        ploty = sns.barplot(x = counts.index, y = counts, palette = palette)
        ploty.set_title('VCT Totals Minus Starting Year')
        ploty.set_xlabel('VCT\'s')
        ploty.set_xticklabels(labels = vct_names_list, rotation = 85)
        ploty.set_ylabel('Count')
        plt.savefig(f'{designation} Counts Minus Starting Year.png', dpi = 600)
        plt.show()
    if designation == 'BMU':
        index = pd.Series(sorted(vegdat['BMU'].value_counts().index))
        index
        counts = pd.Series(vegdat['BMU']).value_counts()
        counts = counts.sort_index(ascending = True)
        counts
        
        # Set the palette
        palette = sns.color_palette("pastel", size)
        ploty = sns.barplot(x = counts.index, y = counts, palette = palette)
        ploty.set_title('BMU Totals Minus Starting Year')
        ploty.set_xlabel('BMU\'s')
        ploty.set_ylabel('Count')
        plt.savefig(f'{designation} Counts Minus Starting Year.png', dpi = 600)
        plt.show()
    return counts

vct_counts_minus_starting = counts_minus_starting(vegdat, 'VCT', vct_palette)
bmu_counts_minus_starting = counts_minus_starting(vegdat, 'BMU', 'pastel')

year_site = pd.Series(index = sorted(vegdat['Year'].unique()), name = 'Total Sites Measured')
for year in year_dict:
    df = year_dict.get(year)
    unique_sites = df['Site'].unique()
    val_count_sites = df['Site'].value_counts()
    num_sites = len(df['Site'])
    for index in sorted(year_dict.keys()):
        
        if index == year:
            year_site.loc[year] = num_sites
            

years1 = sorted(vegdat['Year'].unique())

year_site_df = pd.DataFrame({'Year':years1, 'Total Sites Measured':year_site})

plot = sns.scatterplot(x = year_site_df['Year'], y = year_site_df['Total Sites Measured'])
plot.set_title('CRMS Stations Measured per Year')
plt.show()

std_sites_measured = np.std(year_site_df['Total Sites Measured'].iloc[1:])
mean_sites_measured = np.mean(year_site_df['Total Sites Measured'].iloc[1:])


def masking(comp_df, threshold, direction):
    mask = np.zeros_like(comp_df, dtype=bool)
    
    if direction == 'greater than':
        for index, val in comp_df.iterrows():
            
            n = 0 
            for num in val:
                
                        
                if num > threshold:
                    mask[index -1, n] = True
                    n += 1
                else:
                    n += 1
    if direction == 'less than':
        for index, val in comp_df.iterrows():
            
            n = 0
            for num in val:
                if num < threshold:
                    mask[index -1, n] = True
                    n += 1
                else:
                    n += 1
                    
    return mask


def Transition(start_years, site_dict, sites, designation):
    change = {}
    for i in sites:
        #Create a list to populate
        v = []
        #get site dataframe
        df = site_dict.get(i)
        #get list of vcts
        change_list = df.iloc[0:, - designation]
        list_length = len(change_list) - 1
        for value in change_list:
            #print('for loop')
            v = []
            #Make counter 1
            j = 1          
            #Make counter 2
            n = 0
            #Get current and next item in vct list
            while j <= list_length:
                #print('while loop')
                h = change_list.iloc[n]
                k = change_list.iloc[j]
            #conditional: if they are not the same vct ID...
                if h != k:
                    #append the two as a tuple, starting with the current item
                    #and then the next. This is essentially saying vct1 turns 
                    # into vct 2
                    v.append((h, k))
                #Increase the counters by 1
                j += 1
                n += 1
            # Update dictionary with site num and list of tuples
            change.update({i:v})
    #All Done with this part
    #Clean Dictionary
    dic = {}
    v = []
    if designation == 2:
        for bmu in bmus:
            # Get list of tuples
            for i in sites:
                tup_list = change.get(i)
                n = 0
                # Conditional to check if vct matches the current vct in list
                # Then, append second index of tuple to temporary list if 
                #   conditions are met
                while n < len(tup_list):
                    if n < len(tup_list) -1 and tup_list[n][0] == bmu:
                        m = tup_list[n][1]
                        v.append(m)
                        n += 1
                    else:
                        n += 1
            dic.update({bmu:v})
            v = []
    if designation == 1:
        for vct in vcts:
            # Get list of tuples
            for i in sites:
                tup_list = change.get(i)
                n = 0
                # Conditional to check if vct matches the current vct in list
                # Then, append second index of tuple to temporary list if 
                #   conditions are met
                while n < len(tup_list):
                    if n < len(tup_list) -1 and tup_list[n][0] == vct:
                        m = tup_list[n][1]
                        v.append(m)
                        n += 1
                    else:
                        n += 1
            dic.update({vct:v})
            v = []
    return dic

trans = Transition(start_years, site_dict, sites, 1)
dic = {}
for i in trans:
    x = trans.get(i)
    x = pd.array(x)
    x = x.value_counts()
    dic.update({i:x})

dickeys = sorted(dic.keys())

n=0
for i in trans:
    x = trans.get(i)
    x = pd.array(x)
    plot = sns.barplot(x=x.value_counts().index, y=x.value_counts(), palette = vct_palette)
    plot.set_title(f'VCT {i}: {vct_lookup_dict.get(i)}')
    plot.set_ylabel(f'Times VCT {i} changed into VCT x')
    plot.set_xlabel('VCT x')
    labs = [t.get_text() for t in plot.get_xticklabels()]
    labs = [int(i) for i in labs]
    v = []
    for val in labs:
        v.append(vct_lookup_dict.get(val))
    print(v)
    plot.set_xticklabels(v, rotation = 85)
    plt.savefig(f'Plots/BMU and VCT Trajectories/VCT_{i}_change_histogram.png', dpi = 600)
    plt.show()
    
    dic.update({i:x})
    n += 1


#bmu_trans = Transition(start_years, site_dict, sites, 2)
#bmu_trans.keys()
vct_trans = Transition(start_years, site_dict, sites, 1)
vct_trans.keys()

'''
def Transition_By_Year_VCT(start_years, year_dict, site_dict, sites, designation):
    dic_final = {}
    change= {}
    
    for year in year_dict.keys():
        
        year_df = year_dict.get(year)
        year_site_dict = dict(tuple(year_df.groupby('Site')))
        print(year_site_dict)
        year_sites = year_df['Site'].unique()
        year_trans = Transition(start_years, year_site_dict, year_sites, 1)
        for i in year_sites:
            #Create a list to populate
            v = []
            #get site dataframe
            year_trans_dic = year_trans.get(year)
            df = year_trans_dic.get(i)
            #get list of vcts
            change_list = df.iloc[0:, - designation]
            list_length = len(change_list) - 1
            for value in change_list:
                #print('for loop')
                v = []
                #Make counter 1
                j = 1          
                #Make counter 2
                n = 0
                #Get current and next item in vct list
                while j <= list_length:
                    #print('while loop')
                    h = change_list.iloc[n]
                    k = change_list.iloc[j]
                #conditional: if they are not the same vct ID...
                    if h != k:
                        #append the two as a tuple, starting with the current item
                        #and then the next. This is essentially saying vct1 turns 
                        # into vct 2
                        v.append((h, k))
                    #Increase the counters by 1
                    j += 1
                    n += 1
                # Update dictionary with site num and list of tuples
                change.update({i:v})
        #All Done with this part
        #Clean Dictionary
        dic = {}
        v = []
        if designation == 2:
            for bmu in bmus:
                # Get list of tuples
                for i in year_sites:
                    tup_list = change.get(i)
                    n = 0
                    # Conditional to check if vct matches the current vct in list
                    # Then, append second index of tuple to temporary list if 
                    #   conditions are met
                    while n < len(tup_list):
                        if n < len(tup_list) -1 and tup_list[n][0] == bmu:
                            m = tup_list[n][1]
                            v.append(m)
                            n += 1
                        else:
                            n += 1
                dic.update({bmu:v})
                v = []
        if designation == 1:
            for vct in vcts:
                # Get list of tuples
                for i in year_sites:
                    tup_list = change.get(i)
                    n = 0
                    # Conditional to check if vct matches the current vct in list
                    # Then, append second index of tuple to temporary list if 
                    #   conditions are met
                    while n < len(tup_list):
                        if n < len(tup_list) -1 and tup_list[n][0] == vct:
                            m = tup_list[n][1]
                            v.append(m)
                            n += 1
                        else:
                            n += 1
                dic.update({vct:v})
                v = []
            dic_final.update({year:dic})
    return dic_final
'''
#ttt = Transition_By_Year_VCT(start_years, year_dict, site_dict, sites, 1)

def change_matrix(dictionary, designation, vmax):
    
    if designation == 'VCT':
        _counts = vct_counts_minus_starting
        size = 12
    if designation == 'BMU':    
        _counts = bmu_counts_minus_starting
        size = 262
    dic = {}
    for i in dictionary:
        x = dictionary.get(i)
        
        x = pd.array(x)
        x = x.value_counts()
        dic.update({i:x})
    
    dickeys = sorted(dictionary.keys())
    
    new_df = pd.DataFrame(columns = range(1,size), index = range(1,size))
    
    diag_df = pd.DataFrame(columns = range(1,size), index = range(1,size))
    for i in dickeys:
            x = dic.get(i)
            
            y = pd.Series(x)
            
            for j in y.index:
           
                
                new_df.iloc[j-1, i-1] = y[j]
            new_df.iloc[i-1,i-1] = _counts[i] - sum(new_df.iloc[:,i-1]  )              
    new_df = new_df.transpose()            
    new_df = new_df.fillna(0)
    comp_df = new_df
    
    for i, val in comp_df.iterrows():
        diag_df.iloc[i-1,i-1] = comp_df.iloc[i-1,i-1]/_counts.iloc[i-1]
    
    for index, values in comp_df.iterrows():
        
        comp_df.iloc[index-1,:] = round(100 * comp_df.iloc[index-1,:] / _counts.iloc[index-1], 200)
    
    mask = masking(comp_df, 0.001, 'less than')
    mask2 = comp_df > 90
    mask_all = mask | mask2
    fig, ax = plt.subplots(figsize = (8,6))
    changemap = sns.heatmap(comp_df, ax = ax, xticklabels = vct_names_list, yticklabels = vct_names_list,
                            annot=True, cmap='coolwarm', cbar=True, fmt=".2f", linewidths=.5, 
                linecolor='black', mask = mask, vmax = vmax) # annot_kws={"size": 8})
    diagonal = comp_df.copy()
    diagonal[diagonal <= 90] = np.nan
    #sns.heatmap(diag_df, cmap = ListedColormap(['pink']), cbar = False, mask = mask2)
    changemap.set_title(f'{designation} Change Matrix')
    changemap.set_xlabel('Changed into:')
    changemap.set_ylabel('Changed from:')
    changemap.xaxis.set_ticks_position('top')
    ax.set_xticklabels(changemap.get_xticklabels(), rotation = 85)
    changemap.xaxis.set_label_position('top')
    ax.axhline(y=0, color='black', linewidth=2)
    ax.axhline(y=comp_df.shape[0], color='black', linewidth=2)
    ax.axvline(x=0, color='black', linewidth=2)  
    ax.axvline(x=comp_df.shape[1], color='black', linewidth=2) 
    plt.figure(figsize=(60 , 80))
    plt.savefig(f'Plots/BMU and VCT Trajectories/{designation}_change_matrix.png', dpi = 600)
    plt.show()
    comp_df.to_csv('vct_transition_matrix.csv')
    return comp_df, new_df

vct_matrix, vct_matrix_verbose = change_matrix(vct_trans, 'VCT', 10)

for index, value in vct_matrix.iterrows():
    print(sum(value))

from matplotlib import pyplot as plt
import numpy as np

from deeptime.clustering import BoxDiscretization
from deeptime.markov import TransitionCountEstimator
from deeptime.markov.msm import MaximumLikelihoodMSM
from deeptime.data import prinz_potential
import deeptime.markov as markov
import deeptime.markov.msm as msm

vct_arr = vct_matrix.to_numpy()

print(np.apply_along_axis(sum, axis = 1, arr=vct_arr))
normalized_matrix = vct_arr/vct_arr.sum(axis=1)[:, np.newaxis]

vct_arr = normalized_matrix

mm = markov.msm.MarkovStateModel(vct_arr)
traj = mm.simulate(50000)
print("True Stationary Vector:", mm.stationary_distribution)
stat_dist = mm.stationary_distribution
stat_dist

rel_counts = []
for val in vct_counts:
    val1 = val/sum(vct_counts)
    rel_counts.append(val1)
    
rel_counts = np.array([x*100 for x in rel_counts])
stat_dist = stat_dist*100
print('Relative Counts Overall:', rel_counts, 
      '\nStationary Distribution:', stat_dist)

count_vs_stat_dist = pd.DataFrame({'Counts':rel_counts, 'Stationary Distribution':stat_dist}, 
                                  index = [f'VCT {x}' for x in range(1,12)])

df_melted = count_vs_stat_dist.reset_index().melt(id_vars='index', var_name='Metric', value_name='Value')

print("\nMelted DataFrame:")
print(df_melted)

plt.figure(figsize=(10,8))
ax = sns.barplot(df_melted, x = 'index', 
            y = 'Value', hue = 'Metric', palette='pastel',
            )

ax.set_ylabel('% of Habitat')
ax.set_xlabel('Vegetation Community Type')
sns.despine()
plt.savefig('Stationary Dist vs Count Totals.png', dpi = 600)
plt.show()

#Generate Change coefficients (times changed/times observed)

def gen_change_coef(dickeys):
    v = pd.Series(index = dickeys, dtype = 'float64' )
    n = 0
    for i in dickeys:
        if n < len(dickeys):
            df = dic.get(i)
            coef = sum(dic.get(dickeys[n]))/vct_counts.iloc[n]
            n += 1
            v[n] = round(coef, 4)
            
    
    Change_coef_list = v
    
    
    # Plot Change Coefficients
    fig, ax = plt.subplots()
    
    cmap = plt.get_cmap('cool')
    colors = cmap(np.linspace(0, 1, len(Change_coef_list)))
    
    Change_coeff_plot = plt.bar(Change_coef_list.index, height=Change_coef_list, 
            tick_label = Change_coef_list.index, color = colors)
    
    ax.set_title('VCT Change Coefficients')
    
    def autolabel(rects):
        for rect in rects:
            height = rect.get_height()
            h_string = str(height)
            h_string = h_string[0:4]
            ax.text(rect.get_x() + rect.get_width()/2., height,
                      h_string,
                      ha='center', va='bottom')
    autolabel(Change_coeff_plot)
    ax.set_xlabel('VCT')
    ax.set_ylabel('Change Coefficient')
    ax.set_xticklabels(labels = vct_names_list, rotation = 85)
    plt.savefig('Plots/BMU and VCT Trajectories/VCT_change_coefficients.png', dpi = 600)
    plt.show()
    
    
    vct_change_master = pd.DataFrame(vct_counts)
    vct_change_master['Change Coefficient'] = Change_coef_list
    vct_change_master = vct_change_master.rename(columns={'Community Type' : 'Times Observed'})
    vct_change_master.insert(0, 'VCT', vct_change_master.index)
    vct_change_master = pd.concat([vct_change_master, comp_df], axis = 1)
    vct_change_master.to_csv('VCT Change Data.csv')
    
    return vct_change_master

change_coef = gen_change_coef(dickeys)


xtrans = Transition(start_years, site_dict, sites, 2)
dic = {}
for i in xtrans:
    x = xtrans.get(i)
    x = pd.array(x)
    x = x.value_counts()
    dic.update({i:x})

dickeys = sorted(dic.keys())

new_df = pd.DataFrame(columns = range(1,260), index = range(1,260))
new_df

for i in dickeys:
        x = dic.get(i)
        x = pd.Series(x)
        x.index
        n = 0
        for j in x.index:
            
            new_df.loc[i, j] = x.loc[j]
            
            n += 1


new_df = new_df.transpose()            
new_df = new_df.fillna(0)
comp_df = new_df

mask = masking(comp_df, 0, 'less than')
fig, ax = plt.subplots(figsize=(50, 30))
changemap = sns.heatmap(comp_df, annot = False, cmap='coolwarm', cbar=False, fmt=".2f", linewidths=.3, 
            linecolor='black')
changemap.set_title('BMU Change Matrix')
changemap.set_xlabel('Changed into:')
changemap.set_ylabel('Changed from:')
changemap.xaxis.set_ticks_position('top')
changemap.locator_params(axis='both', nbins=64)
changemap.xaxis.set_label_position('top')
plt.savefig('Plots/BMU and VCT Trajectories/BMU_change_matrix.png', dpi = 600)
plt.show()

# STABILITY MATRIX #

trans = Transition(start_years, site_dict, sites, 1)
trans
dic = {}
for i in trans:
    x = trans.get(i)
    x = pd.array(x)
    x = x.value_counts()
    
    dic.update({i:x})

dickeys = sorted(dic.keys())

new_df = pd.DataFrame(columns = range(1,12), index = range(1,12))
new_df

for i in dickeys:
        x = dic.get(i)
        y = pd.Series(x)
        for j in y.index:
            new_df.iloc[j-1, i-1] = y[j]
new_df
new_df = new_df.transpose()            
new_col = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
#new_df.insert(0, 'VCTs', new_col)
new_df = new_df.fillna(0)
comp_df = new_df
comp_df
for index, values in comp_df.iterrows():

    comp_df.iloc[index-1,:] = 1- (comp_df.iloc[index-1,:] / vct_counts.iloc[index-1])


    
mask = masking(comp_df, 0.995, 'greater than')

changemap = sns.heatmap(comp_df, annot=True, cmap='magma'
                        , cbar=False, fmt=".2f",            linewidths=.5, 
            linecolor='black', mask = mask)

changemap.set_title('VCT Stability Matrix')
changemap.set_xlabel('Changed into:')
changemap.set_ylabel('Changed from:')
changemap.xaxis.set_ticks_position('top')
changemap.xaxis.set_label_position('top')
plt.figure(figsize=(30, 30))
plt.savefig('Plots/BMU and VCT Trajectories/VCT_stability_matrix.png', dpi = 600)
plt.show()

#############

xtrans = Transition(start_years, site_dict, sites, 2)
dic = {}
for i in xtrans:
    x = xtrans.get(i)
    x = pd.array(x)
    x = x.value_counts()
    dic.update({i:x})

dickeys = sorted(dic.keys())

new_df = pd.DataFrame(columns = range(1,260), index = range(1,260))
new_df

for i in dickeys:
        x = dic.get(i)
        x = pd.Series(x)
        for j in x.index:
            new_df.loc[i, j] = x.loc[j]
            
            


new_df = new_df.transpose()            
new_df = new_df.fillna(0)
comp_df = new_df


mask = masking(comp_df, 0.005, 'less than')
fig, ax = plt.subplots(figsize=(50, 30))
changemap = sns.heatmap(comp_df, annot = True, cmap='coolwarm', cbar=False, fmt=".2f", linewidths=.5, 
            linecolor='black', mask = mask)
changemap.set_title('BMU Stabililty Matrix')
changemap.set_xlabel('Changed into:')
changemap.set_ylabel('Started as:')
changemap.xaxis.set_ticks_position('top')
changemap.locator_params(axis='both', nbins=10)
changemap.xaxis.set_label_position('top')
plt.savefig('Plots/BMU and VCT Trajectories/BMU_stability_matrix.png', dpi = 600)
plt.show()

#Stability coef
print('STABILITY SECTION \n \n STABILITY SECTION !!!')

trans = Transition(start_years, site_dict, sites, 1)
trans

dic = {}
for i in trans:
    x = trans.get(i)
    x = pd.array(x)
    x = x.value_counts()
    
    dic.update({i:x})

dickeys = sorted(dic.keys())

new_df = pd.DataFrame(columns = range(1,12), index = range(1,12))
new_df

for i in dickeys:
        x = dic.get(i)
        y = pd.Series(x)
        for j in y.index:
            new_df.iloc[j-1, i-1] = y[j]
new_df
new_df = new_df.transpose()            
new_col = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
#new_df.insert(0, 'VCTs', new_col)
new_df = new_df.fillna(0)
comp_df = new_df
comp_df

v = pd.Series(index = dickeys, dtype = 'float64' )
n = 0
for i in dickeys:
    if n < len(dickeys):
        df = dic.get(i)
        coef = 1 - sum(dic.get(dickeys[n]))/vct_counts.iloc[n]
        n += 1
        v[n] = round(coef, 3)
        

Stable_coef_list = v

ax = sns.barplot(x = Stable_coef_list.index, y = Stable_coef_list, palette = vct_palette)
ax.set_title('VCT Stability Coefficients')
ax.set_xticklabels(vct_names_list, rotation = 85)
for num in list(range(0,11)):
    ax.bar_label(ax.containers[num])
ax.set_xlabel('VCT')
ax.set_ylabel('Change Coefficient')
plt.savefig('VCT Stability Coefficient Plot.png', dpi = 600)
plt.show()
# Plot Change Coefficients
'''
fig, ax = plt.subplots()

cmap = plt.get_cmap('cool')
colors = cmap(np.linspace(0, 1, len(Stable_coef_list)))

Stable_coeff_plot = plt.bar(Stable_coef_list.index, height=Stable_coef_list, 
        tick_label = Stable_coef_list.index, color = colors)

ax.set_title('VCT Stability Coefficients')
plt.savefig('VCT Stability Coefficient Plot.png', dpi = 600)

def autolabel(rects):
    for rect in rects:
        height = rect.get_height()
        h_string = str(height)
        h_string = h_string[0:4]
        ax.text(rect.get_x() + rect.get_width()/2., height,
                  h_string,
                  ha='center', va='bottom')
autolabel(Stable_coeff_plot)
ax.set_xlabel('VCT')
ax.set_ylabel('Stability Coefficient')
plt.savefig('Plots/BMU and VCT Trajectories/VCT_Stability_coefficients.png', dpi = 300)
plt.show()
'''
import numpy as np
from matplotlib import pyplot as plt
from scipy.cluster.hierarchy import dendrogram

from sklearn.cluster import AgglomerativeClustering
from sklearn.datasets import load_iris

site_dict
df = pd.DataFrame()
for site in site_dict.keys():
    site_df = site_dict.get(site)
    vctlist = pd.array([int(x) for x in site_df['Community Type']])
    years = site_df['Year']
    vctlist.index = years
    df[f'{site}']=vctlist
    print(df)
df1 = df 
df.fillna(method = 'ffill', inplace = True)
df.fillna(method = 'bfill', inplace = True)

def plot_dendrogram(model, **kwargs):
    # Create linkage matrix and then plot the dendrogram

    # create the counts of samples under each node
    counts = np.zeros(model.children_.shape[0])
    n_samples = len(model.labels_)
    for i, merge in enumerate(model.children_):
        current_count = 0
        for child_idx in merge:
            if child_idx < n_samples:
                current_count += 1  # leaf node
            else:
                current_count += counts[child_idx - n_samples]
        counts[i] = current_count

    linkage_matrix = np.column_stack(
        [model.children_, model.distances_, counts]
    ).astype(float)

    # Plot the corresponding dendrogram
    dendrogram(linkage_matrix, **kwargs)


iris = load_iris()
X = df

# setting distance_threshold=0 ensures we compute the full tree.
model = AgglomerativeClustering(distance_threshold=0, n_clusters=None)

model = model.fit(X)
plt.title("Hierarchical Clustering Dendrogram")
# plot the top three levels of the dendrogram
plot_dendrogram(model, truncate_mode="level", p=3)
plt.xlabel("Number of points in node (or index of point if no parenthesis).")
plt.show()

