class PromptEngine:
    """
    Advanced prompt engineering system that adapts responses based on sentiment.
    Uses carefully crafted prompts to generate contextual AI responses.
    """
    
    def __init__(self):
        self.positive_prompts = [
            "That's wonderful! ",
            "That sounds fantastic! ",
            "I'm thrilled to hear that! "
        ]
        
        self.negative_prompts = [
            "I'm sorry to hear that. ",
            "That's unfortunate. ",
            "I understand your frustration. "
        ]
        
        self.neutral_prompts = [
            "Interesting observation. ",
            "That's worth noting. ",
            "I see what you mean. "
        ]
    
    def generate_response(self, user_input, sentiment_label, sentiment_score):
        """
        Generate an AI response based on user input and detected sentiment.
        
        Args:
            user_input (str): The original user message
            sentiment_label (str): POSITIVE or NEGATIVE
            sentiment_score (float): Confidence score (0-1)
        
        Returns:
            str: AI-generated response with context awareness
        """
        
        # Select appropriate prompt template based on sentiment
        if sentiment_label == "POSITIVE":
            base_prompt = self.positive_prompts[hash(user_input) % len(self.positive_prompts)]
            followup = self._get_positive_followup(user_input, sentiment_score)
        else:
            base_prompt = self.negative_prompts[hash(user_input) % len(self.negative_prompts)]
            followup = self._get_negative_followup(user_input, sentiment_score)
        
        return base_prompt + followup
    
    def _get_positive_followup(self, user_input, confidence):
        """Generate positive sentiment follow-up messages."""
        followups = [
            "Your enthusiasm is inspiring! Keep up that energy.",
            "This positive perspective makes a real difference.",
            "I love the optimism here!",
            "Your excitement is contagious!"
        ]
        return followups[hash(user_input) % len(followups)]
    
    def _get_negative_followup(self, user_input, confidence):
        """Generate empathetic responses for negative sentiment."""
        if confidence > 0.95:
            # Very strong negative sentiment
            return "Let's talk about how to improve this situation."
        else:
            # Moderate negative sentiment
            return "Perhaps we can find a solution together."