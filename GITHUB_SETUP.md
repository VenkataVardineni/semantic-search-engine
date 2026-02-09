# GitHub Repository Setup

Follow these steps to create and push this project to GitHub:

## 1. Create GitHub Repository

1. Go to [GitHub](https://github.com) and sign in
2. Click the "+" icon in the top right corner
3. Select "New repository"
4. Repository name: `semantic-search-engine`
5. Description: "Vector-based semantic search engine using Sentence Transformers and FAISS"
6. Choose Public or Private
7. **Do NOT** initialize with README, .gitignore, or license (we already have these)
8. Click "Create repository"

## 2. Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
cd "/Users/venkatarevanth/Semantic Search"

# Add remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/semantic-search-engine.git

# Rename branch to main if needed (GitHub uses 'main' by default)
git branch -M main

# Push all commits to GitHub
git push -u origin main
```

## 3. Verify

Visit your repository on GitHub to verify all files and commits are present:
- `https://github.com/YOUR_USERNAME/semantic-search-engine`

You should see all 4 commits:
1. chore: scaffold semantic search engine
2. feat: add embedding pipeline and FAISS/pgvector indexer
3. feat: add semantic search CLI and API
4. chore: add Dockerfile and documentation

## Alternative: Using SSH

If you prefer SSH:

```bash
git remote add origin git@github.com:YOUR_USERNAME/semantic-search-engine.git
git push -u origin main
```

