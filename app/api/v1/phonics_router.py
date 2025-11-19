from __future__ import annotations

from typing import Dict, List

from fastapi import APIRouter, Depends, HTTPException, Request, status

from app.models.phonics_model import Phonic

router = APIRouter(tags=["phonics"])


def get_phonics_store(request: Request) -> Dict[str, Phonic]:
    store = getattr(request.app.state, "phonics_by_id", None)
    if store is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Phonics data not initialized.",
        )
    return store


def get_categories_store(request: Request) -> List[str]:
    categories = getattr(request.app.state, "categories", None)
    if categories is None:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Category data not initialized.",
        )
    return categories


@router.get("/phonics", response_model=List[Phonic])
async def list_phonics(phonics_by_id: Dict[str, Phonic] = Depends(get_phonics_store)) -> List[Phonic]:
    return list(phonics_by_id.values())


@router.get("/phonics/{phonic_id}", response_model=Phonic)
async def get_phonic(
    phonic_id: str,
    phonics_by_id: Dict[str, Phonic] = Depends(get_phonics_store),
) -> Phonic:
    phonic = phonics_by_id.get(phonic_id)
    if phonic is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Phonic ID: '{phonic_id}' not found.",
        )
    return phonic


@router.get("/categories", response_model=List[str])
async def list_categories(categories: List[str] = Depends(get_categories_store)) -> List[str]:
    return categories
