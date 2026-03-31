from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    birth_date_dt: Optional[Any]=None
    gender: Optional[str]=None
    bio: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    birth_date_dt: Optional[Any]=None
    gender: Optional[str]=None
    bio: Optional[str]=None
    class Config:
        from_attributes = True


class Likes(BaseModel):
    actor_id: int
    target_id: int
    is_super_like: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadLikes(BaseModel):
    actor_id: int
    target_id: int
    is_super_like: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    user_a_id: Optional[Union[int, float]]=None
    user_b_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadMatches(BaseModel):
    user_a_id: Optional[Union[int, float]]=None
    user_b_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    subscription_tier: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    user_a_id: Optional[int]=None
    user_b_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_a_id: Optional[Union[int, float]]=None
    user_b_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    birth_date_dt: Optional[str]=None
    gender: Optional[str]=None
    bio: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    display_name: Optional[str]=None
    birth_date_dt: Optional[str]=None
    gender: Optional[str]=None
    bio: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    match_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLikes(BaseModel):
    actor_id: Union[int, float] = Field(...)
    target_id: Union[int, float] = Field(...)
    is_super_like: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLikesActorId(BaseModel):
    actor_id: Union[int, float] = Field(...)
    target_id: Union[int, float] = Field(...)
    is_super_like: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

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


class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLikesActorIdQueryParams(BaseModel):
    """Query parameter validation for get_likes_actor_id"""
    actor_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLikesActorIdQueryParams(BaseModel):
    """Query parameter validation for delete_likes_actor_id"""
    actor_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
