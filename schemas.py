from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ElectionModels(BaseModel):
    user_id: Optional[Union[int, float]]=None
    model_name: Optional[str]=None
    config_settings: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadElectionModels(BaseModel):
    user_id: Optional[Union[int, float]]=None
    model_name: Optional[str]=None
    config_settings: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ModelSnapshots(BaseModel):
    model_id: int
    jurisdiction_id: int
    projected_winner: Optional[str]=None
    confidence_score: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadModelSnapshots(BaseModel):
    model_id: int
    jurisdiction_id: int
    projected_winner: Optional[str]=None
    confidence_score: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Jurisdictions(BaseModel):
    name: Optional[str]=None
    electoral_votes: Optional[Union[int, float]]=None
    historical_lean: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadJurisdictions(BaseModel):
    name: Optional[str]=None
    electoral_votes: Optional[Union[int, float]]=None
    historical_lean: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Polls(BaseModel):
    jurisdiction_id: Optional[Union[int, float]]=None
    source_name: Optional[str]=None
    value_candidate_a: Optional[float]=None
    value_candidate_b: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadPolls(BaseModel):
    jurisdiction_id: Optional[Union[int, float]]=None
    source_name: Optional[str]=None
    value_candidate_a: Optional[float]=None
    value_candidate_b: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostElectionModels(BaseModel):
    user_id: Optional[Union[int, float]]=None
    model_name: Optional[str]=None
    config_settings: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutElectionModelsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    model_name: Optional[str]=None
    config_settings: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostModelSnapshots(BaseModel):
    model_id: Union[int, float] = Field(...)
    jurisdiction_id: Union[int, float] = Field(...)
    projected_winner: Optional[str]=None
    confidence_score: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutModelSnapshotsModelId(BaseModel):
    model_id: Union[int, float] = Field(...)
    jurisdiction_id: Union[int, float] = Field(...)
    projected_winner: Optional[str]=None
    confidence_score: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostJurisdictions(BaseModel):
    name: Optional[str]=None
    electoral_votes: Optional[Union[int, float]]=None
    historical_lean: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutJurisdictionsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    electoral_votes: Optional[Union[int, float]]=None
    historical_lean: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPolls(BaseModel):
    jurisdiction_id: Optional[Union[int, float]]=None
    source_name: Optional[str]=None
    value_candidate_a: Optional[Any]=None
    value_candidate_b: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPollsId(BaseModel):
    id: Union[int, float] = Field(...)
    jurisdiction_id: Optional[Union[int, float]]=None
    source_name: Optional[str]=None
    value_candidate_a: Optional[Any]=None
    value_candidate_b: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetElectionModelsIdQueryParams(BaseModel):
    """Query parameter validation for get_election_models_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteElectionModelsIdQueryParams(BaseModel):
    """Query parameter validation for delete_election_models_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetModelSnapshotsModelIdQueryParams(BaseModel):
    """Query parameter validation for get_model_snapshots_model_id"""
    model_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteModelSnapshotsModelIdQueryParams(BaseModel):
    """Query parameter validation for delete_model_snapshots_model_id"""
    model_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetJurisdictionsIdQueryParams(BaseModel):
    """Query parameter validation for get_jurisdictions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPollsIdQueryParams(BaseModel):
    """Query parameter validation for get_polls_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePollsIdQueryParams(BaseModel):
    """Query parameter validation for delete_polls_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteJurisdictionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_jurisdictions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
