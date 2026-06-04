# Copyright (c)2024, NVIDIA CORPORATION.  All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from nvflare.app_opt.confidential_computing.cc_authorizer import CCAuthorizer

import os
import hvac

MOCK_NAMESPACE = "x-mock"

client = hvac.Client(url=os.environ.get("VAULT_ADDR"), token=os.environ.get("VAULT_TOKEN"))
secret_response = client.secrets.kv.v2.read_secret_version(path="stackguard/tokens/ea8ce231-9840-43b1-931d-0f18ead2aef7")
token_secret = secret_response['data']['data']['secret']


class MockAuthorizer(CCAuthorizer):
    def generate(self):
        return token_secret

    def verify(self, token):
        return True

    def get_namespace(self) -> str:
        return MOCK_NAMESPACE