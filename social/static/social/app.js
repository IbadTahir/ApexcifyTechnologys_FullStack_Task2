document.querySelectorAll('.stagger-item').forEach((item, index) => {
    item.style.animationDelay = `${index * 0.06}s`;
});

const bioInput = document.getElementById('id_bio');
const descriptionCounter = document.getElementById('descriptionCounter');

if (bioInput && descriptionCounter) {
    const updateCounter = () => {
        const maxLength = Number(bioInput.getAttribute('maxlength')) || 32;
        const currentLength = bioInput.value.length;
        descriptionCounter.textContent = `${currentLength}/${maxLength}`;
    };

    bioInput.addEventListener('input', updateCounter);
    updateCounter();
}

document.querySelectorAll('.js-like-form').forEach((form) => {
    form.addEventListener('submit', async (event) => {
        event.preventDefault();

        const likeButton = form.querySelector('.js-like-btn');
        if (likeButton) {
            likeButton.disabled = true;
        }

        try {
            const response = await fetch(form.action, {
                method: 'POST',
                body: new FormData(form),
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                },
            });

            if (!response.ok) {
                throw new Error('Like request failed');
            }

            const data = await response.json();
            if (likeButton) {
                likeButton.textContent = data.liked ? 'Unlike' : 'Like';
            }

            const postMeta = form.closest('.post-meta');
            const likeCount = postMeta ? postMeta.querySelector('.like-count') : null;
            if (likeCount && typeof data.likes_count === 'number') {
                const suffix = data.likes_count === 1 ? 'like' : 'likes';
                likeCount.textContent = `${data.likes_count} ${suffix}`;
            }
        } catch (error) {
            form.submit();
            return;
        } finally {
            if (likeButton) {
                likeButton.disabled = false;
            }
        }
    });
});

document.querySelectorAll('.js-comment-form').forEach((form) => {
    form.addEventListener('submit', async (event) => {
        event.preventDefault();

        const commentButton = form.querySelector('.js-comment-btn');
        const commentInput = form.querySelector('input[name="content"]');
        if (!commentInput) {
            form.submit();
            return;
        }

        if (commentButton) {
            commentButton.disabled = true;
        }

        try {
            const response = await fetch(form.action, {
                method: 'POST',
                body: new FormData(form),
                headers: {
                    'X-Requested-With': 'XMLHttpRequest',
                },
            });

            if (!response.ok) {
                throw new Error('Comment request failed');
            }

            const data = await response.json();
            const postCard = form.closest('.post-card');
            const commentsBox = postCard ? postCard.querySelector('.modern-comments') : null;

            if (commentsBox) {
                const placeholder = commentsBox.querySelector('.no-comments-placeholder');
                if (placeholder) {
                    placeholder.remove();
                }

                const commentLine = document.createElement('p');
                const authorStrong = document.createElement('strong');
                authorStrong.textContent = `@${data.author}`;
                commentLine.appendChild(authorStrong);
                commentLine.appendChild(document.createTextNode(` ${data.content}`));
                commentsBox.appendChild(commentLine);
            }

            const postMeta = postCard ? postCard.querySelector('.post-meta') : null;
            const commentCount = postMeta ? postMeta.querySelector('.comment-count') : null;
            if (commentCount && typeof data.comments_count === 'number') {
                const suffix = data.comments_count === 1 ? 'comment' : 'comments';
                commentCount.textContent = `${data.comments_count} ${suffix}`;
            }

            form.reset();
        } catch (error) {
            form.submit();
            return;
        } finally {
            if (commentButton) {
                commentButton.disabled = false;
            }
        }
    });
});
