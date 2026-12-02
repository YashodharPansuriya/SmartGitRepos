from langchain.evaluation import load_evaluator, EvaluatorType, EmbeddingDistance, Criteria
from langchain_core.language_models import BaseLanguageModel
from langchain_core.embeddings import Embeddings
import time


def llm_metrics_response(prediction_summary, input_url=None,
                         reference_summary=None, similarity_result=None):
    result = {
        "prediction_summary": prediction_summary,
        "score": similarity_result["score"]
    }
    if input_url is not None:
        result["input_url"] = input_url
    if reference_summary is not None:
        result["reference_summary"] = reference_summary
    if "reasoning" in similarity_result and similarity_result["reasoning"] is not None:
        result["reasoning"] = similarity_result["reasoning"]
    if "value" in similarity_result and similarity_result["value"] is not None:
        result["value"] = similarity_result["value"]
    return result


def user_input(input_query=None):
    if input_query is not None and not isinstance(input_query, list):
        input_query = [input_query]
    return input_query


class SimilarityScore:
    def __init__(self, llm: BaseLanguageModel, embedding: Embeddings):
        self.llm = llm
        self.embedding = embedding

    def embedding_metrics(self, prediction_summary, reference_summary):
        prediction_summary = user_input(prediction_summary)
        reference_summary = user_input(reference_summary)

        scores = {}
        for embedding_metric in [EmbeddingDistance.COSINE, EmbeddingDistance.EUCLIDEAN]:
            evaluator = load_evaluator(EvaluatorType.EMBEDDING_DISTANCE, embeddings=self.embedding,
                                       distance_metric=embedding_metric)
            similarity_results = []
            for pred_summary in prediction_summary:
                for ref_summary in reference_summary:
                    similarity_result = evaluator.evaluate_strings(
                        prediction=pred_summary,
                        reference=ref_summary
                    )
                    similarity_result['score'] = (1-similarity_result['score'])*100 
                    similarity_results.append(llm_metrics_response(
                        pred_summary, reference_summary=ref_summary, similarity_result=similarity_result))
                    time.sleep(1)
                time.sleep(1)
            scores[embedding_metric.value] = similarity_results
        return scores

    def get_similarity_metrics(self, prediction_summary, reference_summary, user_input_url, db_target_url):
        embedding_metrics_score = self.embedding_metrics(prediction_summary, reference_summary)

        result_list = []

        for cosine, euclidean in zip(embedding_metrics_score["cosine"], embedding_metrics_score["euclidean"]):
            result = {
                "source_url": user_input_url,
                "target_url": db_target_url,
                "prediction_summary": cosine["prediction_summary"],
                "reference_summary": cosine["reference_summary"],
                "embedding_metrics": {
                    "cosine": cosine["score"],
                    "euclidean": euclidean["score"]
                }
            }
            result_list.append(result)

        return result_list

