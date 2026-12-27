import type {TrainingTarget} from './types';

export const unitName: Record<string,string>={kg_total:'Total external kg',kg_per_hand:'kg per hand',kg_stack:'Machine stack kg',kg_assistance:'Assistance kg (more = easier)',bodyweight:'Bodyweight - no invented kg',kg_added:'Added resistance kg',band_setup:'Band / anchor setup'};
const shortLoadUnit: Record<string,string>={kg_total:'kg total',kg_per_hand:'kg per hand',kg_stack:'kg on the stack',kg_assistance:'kg assistance (more = easier)',bodyweight:'bodyweight',kg_added:'kg added',band_setup:'band / anchor setup'};

export function measurementConvention(unit?:string|null){
  return unit?unitName[unit]??unit:'Measurement convention unavailable';
}
export function loadWithUnit(load_kg:number|null|undefined,unit?:string|null){
  if(load_kg==null)return null;
  const convention=unit?(shortLoadUnit[unit]??unitName[unit]??unit):'kg';
  return `${load_kg} ${convention}`;
}
export function startingLoadRecommendation(target:{set_type?:TrainingTarget['set_type'];load_kg?:number|null},unit?:string|null){
  if(target.set_type==='warmup')return null;
  const load=loadWithUnit(target.load_kg,unit);
  if(load)return `Starting load recommendation: ${load}`;
  if(unit==='bodyweight')return 'Starting load recommendation: bodyweight — no external load';
  if(unit==='kg_assistance')return 'Starting load recommendation: assistance-based — no starting assistance load set; record the assistance used';
  if(unit==='band_setup')return 'Starting load recommendation: band / anchor setup — record the actual band and anchor setup';
  return 'Starting load recommendation: unknown — choose a manageable load at the prescribed RIR';
}
