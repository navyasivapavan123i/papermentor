from fastapi import APIRouter, Depends, File, UploadFile
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.middleware.auth import get_current_user
from app.models.models import User
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse
from app.schemas.common import APIResponse
from app.schemas.paper import AnalyzeRequest, ChatRequest, CompareRequest
from app.services.auth_service import AuthService
from app.services.paper_service import PaperService

router = APIRouter()
auth_service = AuthService()
paper_service = PaperService()


@router.post("/auth/register", response_model=TokenResponse)
async def register(payload: RegisterRequest, db: AsyncSession = Depends(get_db)) -> TokenResponse:
    token = await auth_service.register(payload.email, payload.password, db)
    return TokenResponse(access_token=token)


@router.post("/auth/login", response_model=TokenResponse)
async def login(payload: LoginRequest, db: AsyncSession = Depends(get_db)) -> TokenResponse:
    token = await auth_service.login(payload.email, payload.password, db)
    return TokenResponse(access_token=token)


@router.post("/upload")
async def upload_paper(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    paper = await paper_service.upload(file, user.id, db)
    return {"id": paper.id, "title": paper.title, "filename": paper.filename, "created_at": paper.created_at}


@router.post("/analyze")
async def analyze_paper(
    payload: AnalyzeRequest,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    _ = user
    return await paper_service.analyze(payload.paper_id, db)


@router.post("/chat")
async def chat(
    payload: ChatRequest,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    _ = user
    answer = await paper_service.chat(payload.paper_id, payload.question, db)
    return {"answer": answer}


@router.get("/history")
async def history(db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    papers = await paper_service.history(user.id, db)
    return [{"id": p.id, "title": p.title, "created_at": p.created_at} for p in papers]


@router.get("/paper/{paper_id}")
async def paper(paper_id: int, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    _ = user
    p = await paper_service.get_paper(paper_id, db)
    return {"id": p.id, "title": p.title, "filename": p.filename, "created_at": p.created_at}


@router.delete("/paper/{paper_id}", response_model=APIResponse)
async def delete_paper(paper_id: int, db: AsyncSession = Depends(get_db), user: User = Depends(get_current_user)):
    _ = user
    await paper_service.delete_paper(paper_id, db)
    return APIResponse(message="Paper deleted")


@router.post("/compare")
async def compare(
    payload: CompareRequest,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user),
):
    _ = user
    result = await paper_service.compare(payload.left_paper_id, payload.right_paper_id, db)
    return {"comparison": result}
