# SPDX-FileCopyrightText: Copyright (c) 2024-2025, NVIDIA CORPORATION & AFFILIATES. All rights reserved.
# SPDX-License-Identifier: Apache-2.0
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import logging

from nat.builder.builder import Builder
from nat.builder.function_info import FunctionInfo
from nat.cli.register_workflow import register_function
from nat.data_models.function import FunctionBaseConfig

logger = logging.getLogger(__name__)


class WebQueryToolConfig(FunctionBaseConfig, name="simple_web_query"):
    pass


@register_function(config_type=WebQueryToolConfig)
async def simple_web_query(tool_config: WebQueryToolConfig, builder: Builder):

    import re
    import aiohttp

    async def _simple_web_query(text: str) -> str:
        # Extract URL from text using regex
        url_pattern = r'https?://[^\s<>"{}|\\^`\[\]]+'
        urls = re.findall(url_pattern, text)

        if not urls:
            return "No valid URL found in the text. Please provide a URL starting with http:// or https://"

        url = urls[0]  # Use the first URL found

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
                    if response.status == 200:
                        content = await response.text()
                        # Return first 1000 characters to avoid overwhelming output
                        if len(content) > 1000:
                            return f"Successfully fetched {url}. Content preview (first 1000 chars):\n{content[:1000]}..."
                        return f"Successfully fetched {url}. Content:\n{content}"
                    else:
                        return f"Failed to fetch {url}. HTTP status code: {response.status}"
        except aiohttp.ClientError as e:
            return f"Error fetching {url}: {str(e)}"
        except Exception as e:
            return f"Unexpected error while fetching {url}: {str(e)}"

    # Create a Generic NAT tool that can be used with any supported LLM framework
    yield FunctionInfo.from_fn(
        _simple_web_query,
        description=("A web query tool that extracts and fetches URLs from text. "
                     "It takes text containing a URL as input and returns the content from that URL."))
