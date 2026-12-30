#!/usr/bin/env python3
"""Re-run P07's XGBoost baseline using the public repository's data utilities."""
from __future__ import annotations
import argparse, json, platform, sys, time, types
from pathlib import Path
import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.metrics import mean_absolute_error, mean_squared_error

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--repo',default='upstream',help='Path to authors repository included in this package')
    p.add_argument('--output',default='results')
    args=p.parse_args()
    repo=Path(args.repo).resolve()
    if not (repo/'src'/'data_util.py').exists():
        raise SystemExit(f'Cannot find authors data utility at {repo}/src/data_util.py')
    sys.path.insert(0,str(repo/'src'))
    # tqdm is only used for progress display in the author's data utility. If missing,
    # use a passthrough so this nonessential display dependency does not block the run.
    try:
        import tqdm  # noqa: F401
    except ModuleNotFoundError:
        tq=types.ModuleType('tqdm'); auto=types.ModuleType('tqdm.auto'); auto.tqdm=lambda x,*a,**k:x
        tq.auto=auto; sys.modules['tqdm']=tq; sys.modules['tqdm.auto']=auto
    from data_util import get_data_splits
    image_csv=repo/'Yield_GEE_S2_ByField'/'field_images_grouped.csv'
    temp_csv=repo/'Yield_GEE_TEMP_ByField'/'field_temps.csv'
    images=pd.read_csv(image_csv); temps=pd.read_csv(temp_csv)
    started=time.time()
    splits=get_data_splits(images,temps,repo,'xgb',(20241201,20250228))
    prep_sec=time.time()-started
    out=Path(args.output); out.mkdir(parents=True,exist_ok=True)
    rows=[]
    prediction_rows=[]
    for fold,(Xtr,ytr,Xte,yte,field) in enumerate(splits,1):
        params={'objective':'reg:squarederror','eval_metric':'rmse','tree_method':'hist','learning_rate':0.05,'max_depth':6,'subsample':0.8,'colsample_bytree':0.8}
        dtr=xgb.DMatrix(Xtr,label=ytr); dte=xgb.DMatrix(Xte,label=yte)
        t0=time.time()
        model=xgb.train(params,dtr,num_boost_round=800,evals=[(dte,'val')],early_stopping_rounds=80,verbose_eval=False)
        pred=model.predict(dte,iteration_range=(0,model.best_iteration+1))
        elapsed=time.time()-t0
        prediction_rows.extend({'fold':fold,'held_out_field':field,'sample_index_within_fold':j,'y_true_t_per_ha':float(y),'y_pred_t_per_ha':float(pr)} for j,(y,pr) in enumerate(zip(yte,pred)))
        rmse=float(np.sqrt(mean_squared_error(yte,pred)))
        mae=float(mean_absolute_error(yte,pred))
        row={'fold':fold,'held_out_field':field,'train_rows':len(ytr),'test_rows':len(yte),'rmse_t_per_ha':rmse,'mae_t_per_ha':mae,'best_iteration':int(model.best_iteration),'train_seconds':elapsed,'feature_count':int(Xtr.shape[1])}
        rows.append(row)
        print(f"fold={fold} field={field} train_rows={len(ytr)} test_rows={len(yte)} rmse={rmse:.6f} mae={mae:.6f} best_iteration={model.best_iteration} train_seconds={elapsed:.2f}",flush=True)
    df=pd.DataFrame(rows)
    fold_file=out/'team7_p07_xgb_fold_metrics.csv'; df.to_csv(fold_file,index=False)
    pred_file=out/'team7_p07_xgb_predictions.csv'; pd.DataFrame(prediction_rows).to_csv(pred_file,index=False)
    summary=df[['rmse_t_per_ha','mae_t_per_ha']].agg(['mean','std']).to_dict()
    metadata={'source_repository':'https://github.com/jahnical/yield-pred-models-comp','source_archive_commit':'8f72f8f93f043c42cf2737f2cec6abb754241a8b','python':platform.python_version(),'xgboost':xgb.__version__,'data_metadata_csv':str(image_csv),'metadata_rows_total':int(len(images)),'metadata_unique_fields':int(images.field_name.nunique()),'metadata_rows_after_authors_date_filter':int(len(images[(images.end_date>=20241201)&(images.start_date<=20250228)])),'fields_evaluated':[x['held_out_field'] for x in rows],'fold_count':len(rows),'preparation_seconds':prep_sec,'parameters':'P07 upstream BASE_PARAMS; tuning disabled; 800 rounds; early stopping 80','validation_note':'The public main.py passes the held-out field as validation for early stopping and reporting. This run follows that public code path.','upstream_observed_behavior':['Field8 is explicitly skipped in get_data_splits, leaving seven held-out folds; Field8 remains in training for other folds.','_load_field_temps returns an empty mapping unconditionally (`if temp_df is None or True`), so MODIS LST values do not enter model features.','SOC rasters are included in the repository but are not used by this data utility.','The utility reads 10 Sentinel bands (rasterio indices 2–11), not all 13 described in the paper.']}
    (out/'team7_p07_xgb_run_metadata.json').write_text(json.dumps({'summary_mean_and_sample_sd':summary,'run_metadata':metadata},indent=2),encoding='utf-8')
    print('summary_mean_and_sample_sd='+json.dumps(summary,sort_keys=True))
    print(f'wrote {fold_file} and {pred_file}')
if __name__=='__main__': main()
