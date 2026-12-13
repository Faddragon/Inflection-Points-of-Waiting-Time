# ---------------------------------------------------------------------------
# Run this cell at the END of the authors' working Colab notebook (after df_surv_os and
# df_surv_rfs exist) to create data/df_oral_analytic.xlsx: one row per patient of the final
# cohort, with derived follow-up times and NO names, record numbers or calendar dates.
# It is a helper for the authors; it is not needed to run the supplementary notebook.
# ---------------------------------------------------------------------------
cols_keep = ['CONSDIAG', 'TRATCONS', 'DIAGTRAT', 'IDADE', 'SEXO', 'ECGRUP', 'TOPOGRUP', 'TRATHOSP',
             'HAS_RECURRENCE', 'EVENT_DEATH']

# Patients are identified by the index of df (both df_surv_os and df_surv_rfs were copied from it)
common = df_surv_os.index.intersection(df_surv_rfs.index)
out = df_surv_os.loc[common, cols_keep + ['TIME_MONTHS_OS', 'EVENT_OS']].copy()
out['TIME_MONTHS_RFS'] = df_surv_rfs.loc[common, 'TIME_MONTHS_RFS']
out['EVENT_RECURRENCE'] = df_surv_rfs.loc[common, 'EVENT_RECURRENCE']
out['T_GROUP'] = df.loc[common, 'T_grouped'].astype(str)
out['N_GROUP'] = df.loc[common, 'N_grouped'].astype(str)

# Consistency checks against the numbers reported in the manuscript
assert len(out) == 9880, len(out)
assert int(out['EVENT_OS'].sum()) == 6185, out['EVENT_OS'].sum()
assert int(out['EVENT_RECURRENCE'].sum()) == 6483, out['EVENT_RECURRENCE'].sum()

out = out.sample(frac=1, random_state=0).reset_index(drop=True)   # shuffle rows; drops the original index
out['TIME_MONTHS_OS'] = out['TIME_MONTHS_OS'].round(3)
out['TIME_MONTHS_RFS'] = out['TIME_MONTHS_RFS'].round(3)
out.to_excel('df_oral_analytic.xlsx', index=False)
print(out.shape)
# Download 'df_oral_analytic.xlsx' from the Colab file panel and place it in data/ of the repository.
