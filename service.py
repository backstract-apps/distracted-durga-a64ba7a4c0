from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_election_models(request: Request, db: Session):

    query = db.query(models.ElectionModels)

    election_models_all = query.all()
    election_models_all = (
        [new_data.to_dict() for new_data in election_models_all]
        if election_models_all
        else election_models_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"election_models_all": election_models_all},
    }
    return res


async def get_election_models_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.ElectionModels)
    query = query.filter(and_(models.ElectionModels.id == id))

    election_models_one = query.first()

    election_models_one = (
        (
            election_models_one.to_dict()
            if hasattr(election_models_one, "to_dict")
            else vars(election_models_one)
        )
        if election_models_one
        else election_models_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"election_models_one": election_models_one},
    }
    return res


async def post_election_models(
    request: Request,
    db: Session,
    raw_data: schemas.PostElectionModels,
):
    user_id: Union[int, float] = raw_data.user_id
    model_name: str = raw_data.model_name
    config_settings: str = raw_data.config_settings
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "model_name": model_name,
        "created_at_dt": created_at_dt,
        "config_settings": config_settings,
    }
    new_election_models = models.ElectionModels(**record_to_be_added)
    db.add(new_election_models)
    db.commit()
    # db.refresh(new_election_models)
    election_models_inserted_record = new_election_models.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"election_models_inserted_record": election_models_inserted_record},
    }
    return res


async def put_election_models_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutElectionModelsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    model_name: str = raw_data.model_name
    config_settings: str = raw_data.config_settings
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ElectionModels)
    query = query.filter(and_(models.ElectionModels.id == id))
    election_models_edited_record = query.first()

    if election_models_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "model_name": model_name,
            "created_at_dt": created_at_dt,
            "config_settings": config_settings,
        }.items():
            setattr(election_models_edited_record, key, value)

        db.commit()

        # db.refresh(election_models_edited_record)

        election_models_edited_record = (
            election_models_edited_record.to_dict()
            if hasattr(election_models_edited_record, "to_dict")
            else vars(election_models_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"election_models_edited_record": election_models_edited_record},
    }
    return res


async def delete_election_models_id(
    request: Request, db: Session, id: Union[int, float]
):

    query = db.query(models.ElectionModels)
    query = query.filter(and_(models.ElectionModels.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        election_models_deleted = record_to_delete.to_dict()
    else:
        election_models_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"election_models_deleted": election_models_deleted},
    }
    return res


async def get_model_snapshots(request: Request, db: Session):

    query = db.query(models.ModelSnapshots)

    model_snapshots_all = query.all()
    model_snapshots_all = (
        [new_data.to_dict() for new_data in model_snapshots_all]
        if model_snapshots_all
        else model_snapshots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"model_snapshots_all": model_snapshots_all},
    }
    return res


async def get_model_snapshots_model_id(
    request: Request, db: Session, model_id: Union[int, float]
):

    query = db.query(models.ModelSnapshots)
    query = query.filter(and_(models.ModelSnapshots.model_id == model_id))

    model_snapshots_one = query.first()

    model_snapshots_one = (
        (
            model_snapshots_one.to_dict()
            if hasattr(model_snapshots_one, "to_dict")
            else vars(model_snapshots_one)
        )
        if model_snapshots_one
        else model_snapshots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"model_snapshots_one": model_snapshots_one},
    }
    return res


async def post_model_snapshots(
    request: Request,
    db: Session,
    raw_data: schemas.PostModelSnapshots,
):
    model_id: Union[int, float] = raw_data.model_id
    jurisdiction_id: Union[int, float] = raw_data.jurisdiction_id
    projected_winner: str = raw_data.projected_winner
    confidence_score: float = raw_data.confidence_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "model_id": model_id,
        "created_at_dt": created_at_dt,
        "jurisdiction_id": jurisdiction_id,
        "confidence_score": confidence_score,
        "projected_winner": projected_winner,
    }
    new_model_snapshots = models.ModelSnapshots(**record_to_be_added)
    db.add(new_model_snapshots)
    db.commit()
    # db.refresh(new_model_snapshots)
    model_snapshots_inserted_record = new_model_snapshots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"model_snapshots_inserted_record": model_snapshots_inserted_record},
    }
    return res


async def put_model_snapshots_model_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutModelSnapshotsModelId,
):
    model_id: Union[int, float] = raw_data.model_id
    jurisdiction_id: Union[int, float] = raw_data.jurisdiction_id
    projected_winner: str = raw_data.projected_winner
    confidence_score: float = raw_data.confidence_score
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ModelSnapshots)
    query = query.filter(and_(models.ModelSnapshots.model_id == model_id))
    model_snapshots_edited_record = query.first()

    if model_snapshots_edited_record:
        for key, value in {
            "model_id": model_id,
            "created_at_dt": created_at_dt,
            "jurisdiction_id": jurisdiction_id,
            "confidence_score": confidence_score,
            "projected_winner": projected_winner,
        }.items():
            setattr(model_snapshots_edited_record, key, value)

        db.commit()

        # db.refresh(model_snapshots_edited_record)

        model_snapshots_edited_record = (
            model_snapshots_edited_record.to_dict()
            if hasattr(model_snapshots_edited_record, "to_dict")
            else vars(model_snapshots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"model_snapshots_edited_record": model_snapshots_edited_record},
    }
    return res


async def delete_model_snapshots_model_id(
    request: Request, db: Session, model_id: Union[int, float]
):

    query = db.query(models.ModelSnapshots)
    query = query.filter(and_(models.ModelSnapshots.model_id == model_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        model_snapshots_deleted = record_to_delete.to_dict()
    else:
        model_snapshots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"model_snapshots_deleted": model_snapshots_deleted},
    }
    return res


async def get_jurisdictions(request: Request, db: Session):

    query = db.query(models.Jurisdictions)

    jurisdictions_all = query.all()
    jurisdictions_all = (
        [new_data.to_dict() for new_data in jurisdictions_all]
        if jurisdictions_all
        else jurisdictions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jurisdictions_all": jurisdictions_all},
    }
    return res


async def get_jurisdictions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Jurisdictions)
    query = query.filter(and_(models.Jurisdictions.id == id))

    jurisdictions_one = query.first()

    jurisdictions_one = (
        (
            jurisdictions_one.to_dict()
            if hasattr(jurisdictions_one, "to_dict")
            else vars(jurisdictions_one)
        )
        if jurisdictions_one
        else jurisdictions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jurisdictions_one": jurisdictions_one},
    }
    return res


async def post_jurisdictions(
    request: Request,
    db: Session,
    raw_data: schemas.PostJurisdictions,
):
    name: str = raw_data.name
    electoral_votes: Union[int, float] = raw_data.electoral_votes
    historical_lean: float = raw_data.historical_lean
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "created_at_dt": created_at_dt,
        "electoral_votes": electoral_votes,
        "historical_lean": historical_lean,
    }
    new_jurisdictions = models.Jurisdictions(**record_to_be_added)
    db.add(new_jurisdictions)
    db.commit()
    # db.refresh(new_jurisdictions)
    jurisdictions_inserted_record = new_jurisdictions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jurisdictions_inserted_record": jurisdictions_inserted_record},
    }
    return res


async def put_jurisdictions_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutJurisdictionsId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    electoral_votes: Union[int, float] = raw_data.electoral_votes
    historical_lean: float = raw_data.historical_lean
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Jurisdictions)
    query = query.filter(and_(models.Jurisdictions.id == id))
    jurisdictions_edited_record = query.first()

    if jurisdictions_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at_dt": created_at_dt,
            "electoral_votes": electoral_votes,
            "historical_lean": historical_lean,
        }.items():
            setattr(jurisdictions_edited_record, key, value)

        db.commit()

        # db.refresh(jurisdictions_edited_record)

        jurisdictions_edited_record = (
            jurisdictions_edited_record.to_dict()
            if hasattr(jurisdictions_edited_record, "to_dict")
            else vars(jurisdictions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jurisdictions_edited_record": jurisdictions_edited_record},
    }
    return res


async def get_polls(request: Request, db: Session):

    query = db.query(models.Polls)

    polls_all = query.all()
    polls_all = (
        [new_data.to_dict() for new_data in polls_all] if polls_all else polls_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"polls_all": polls_all},
    }
    return res


async def get_polls_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Polls)
    query = query.filter(and_(models.Polls.id == id))

    polls_one = query.first()

    polls_one = (
        (polls_one.to_dict() if hasattr(polls_one, "to_dict") else vars(polls_one))
        if polls_one
        else polls_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"polls_one": polls_one},
    }
    return res


async def post_polls(
    request: Request,
    db: Session,
    raw_data: schemas.PostPolls,
):
    jurisdiction_id: Union[int, float] = raw_data.jurisdiction_id
    source_name: str = raw_data.source_name
    value_candidate_a: float = raw_data.value_candidate_a
    value_candidate_b: float = raw_data.value_candidate_b
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "source_name": source_name,
        "created_at_dt": created_at_dt,
        "jurisdiction_id": jurisdiction_id,
        "value_candidate_a": value_candidate_a,
        "value_candidate_b": value_candidate_b,
    }
    new_polls = models.Polls(**record_to_be_added)
    db.add(new_polls)
    db.commit()
    # db.refresh(new_polls)
    polls_inserted_record = new_polls.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"polls_inserted_record": polls_inserted_record},
    }
    return res


async def put_polls_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutPollsId,
):
    id: Union[int, float] = raw_data.id
    jurisdiction_id: Union[int, float] = raw_data.jurisdiction_id
    source_name: str = raw_data.source_name
    value_candidate_a: float = raw_data.value_candidate_a
    value_candidate_b: float = raw_data.value_candidate_b
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Polls)
    query = query.filter(and_(models.Polls.id == id))
    polls_edited_record = query.first()

    if polls_edited_record:
        for key, value in {
            "id": id,
            "source_name": source_name,
            "created_at_dt": created_at_dt,
            "jurisdiction_id": jurisdiction_id,
            "value_candidate_a": value_candidate_a,
            "value_candidate_b": value_candidate_b,
        }.items():
            setattr(polls_edited_record, key, value)

        db.commit()

        # db.refresh(polls_edited_record)

        polls_edited_record = (
            polls_edited_record.to_dict()
            if hasattr(polls_edited_record, "to_dict")
            else vars(polls_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"polls_edited_record": polls_edited_record},
    }
    return res


async def delete_polls_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Polls)
    query = query.filter(and_(models.Polls.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        polls_deleted = record_to_delete.to_dict()
    else:
        polls_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"polls_deleted": polls_deleted},
    }
    return res


async def delete_jurisdictions_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Jurisdictions)
    query = query.filter(and_(models.Jurisdictions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        jurisdictions_deleted = record_to_delete.to_dict()
    else:
        jurisdictions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"jurisdictions_deleted": jurisdictions_deleted},
    }
    return res
